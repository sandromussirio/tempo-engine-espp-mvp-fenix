"""
generator.py

Gera um script Python para Blender a partir de:
- input_exemplo.txt com AutoCAD LIST
- regras adicionais explícitas definidas neste arquivo

MVP Fênix — versão 01: CIRCLE 2D → COLUNA_CILINDRO 3D.
"""

from __future__ import annotations

from pathlib import Path

from parser_list import normalize_key, parse_input_file

ROOT = Path(__file__).resolve().parent
INPUT_PATH = ROOT / "input_exemplo.txt"
OUTPUT_PATH = ROOT / "generated" / "MVP_01_gerado.py"
PREFIX = "MVP_01_"

# ============================================================
# REGRAS ADICIONAIS EXPLÍCITAS
# ============================================================
# A chave representa uma palavra de referência do layer.
# O role representa o nome arquitetônico/geométrico do volume gerado.
# CIRCLE é apenas a entidade 2D original do AutoCAD.

REGRAS = {
    "ESTR_VERT_CURVA": {
        "role": "COLUNA_CILINDRO",
        "base_z": 0.20,
        "extrude": 2.00,
        "rgb": [127, 191, 255],
    }
}


def find_rule_for_layer(layer: str) -> dict | None:
    """Encontra regra por similaridade simples de layer."""
    layer_key = normalize_key(layer)

    for rule_key, rule in REGRAS.items():
        normalized_rule_key = normalize_key(rule_key)
        if normalized_rule_key in layer_key or layer_key in normalized_rule_key:
            return rule

    return None


def py_tuple(values: tuple[float, float, float]) -> str:
    return f"({values[0]:.4f}, {values[1]:.4f}, {values[2]:.4f})"


def generate_blender_script() -> str:
    entities = parse_input_file(INPUT_PATH)

    lines: list[str] = []
    lines.append("import os")
    lines.append("import sys")
    lines.append("")
    lines.append("ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))")
    lines.append("")
    lines.append("if ROOT not in sys.path:")
    lines.append("    sys.path.insert(0, ROOT)")
    lines.append("")
    lines.append("from tempo_engine import clean_prefix")
    lines.append("from tempo_engine import create_circle_solid")
    lines.append("")
    lines.append(f'clean_prefix("{PREFIX}")')
    lines.append("")

    generated_count = 0

    for entity in entities:
        rule = find_rule_for_layer(entity.layer)

        if rule is None:
            lines.append(f'# SEM_REGRA: entity={entity.entity_type} layer="{entity.layer}" handle="{entity.handle}"')
            lines.append("")
            continue

        role = rule["role"]
        name = f"{PREFIX}{role}_{entity.handle}"

        if entity.entity_type == "CIRCLE":
            lines.append("create_circle_solid(")
            lines.append(f'    name="{name}",')
            lines.append(f"    center={py_tuple(entity.center)},")
            lines.append(f"    radius={entity.radius:.4f},")
            lines.append(f"    base_z={rule['base_z']},")
            lines.append(f"    extrude={rule['extrude']},")
            lines.append(f"    rgb={rule['rgb']}")
            lines.append(")")
            lines.append("")
            generated_count += 1
        else:
            lines.append(f'# ENTIDADE_AINDA_NAO_SUPORTADA: {entity.entity_type}')
            lines.append("")

    lines.append(f'print("MVP_01_OK — OBJETOS_GERADOS: {generated_count}")')
    lines.append("")

    return "\n".join(lines)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    script = generate_blender_script()
    OUTPUT_PATH.write_text(script, encoding="utf-8")
    print(f"Arquivo gerado: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
