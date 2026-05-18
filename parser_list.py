"""
parser_list.py

Lê texto bruto do AutoCAD LIST e extrai entidades geométricas 2D.
MVP Fênix — versão 01: suporte mínimo a CIRCLE.

Importante:
- CIRCLE é a entidade 2D original do CAD.
- O volume 3D gerado pode ser uma COLUNA_CILINDRO, PILAR_CILINDRICO etc.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CadCircle:
    entity_type: str
    layer: str
    handle: str
    center: tuple[float, float, float]
    radius: float


def normalize_key(value: str) -> str:
    """Normaliza texto para comparação simples de layer/regra."""
    value = value.upper().strip()
    value = value.replace("@", "")
    value = value.replace("_", "")
    value = value.replace("-", "")
    value = value.replace(" ", "")
    value = value.replace('"', "")
    return value


def parse_circle_block(text: str) -> CadCircle:
    """Extrai uma entidade CIRCLE de um bloco AutoCAD LIST."""
    if "CIRCLE" not in text.upper():
        raise ValueError("O texto informado não contém entidade CIRCLE.")

    layer_match = re.search(r'Layer:\s*"?([^"\n]+)"?', text, re.IGNORECASE)
    handle_match = re.search(r'Handle\s*=\s*([A-Za-z0-9]+)', text, re.IGNORECASE)
    center_match = re.search(
        r'center point,\s*X=\s*([-+]?\d*\.?\d+)\s*Y=\s*([-+]?\d*\.?\d+)\s*Z=\s*([-+]?\d*\.?\d+)',
        text,
        re.IGNORECASE,
    )
    radius_match = re.search(r'radius\s+([-+]?\d*\.?\d+)', text, re.IGNORECASE)

    missing = []
    if not layer_match:
        missing.append("layer")
    if not handle_match:
        missing.append("handle")
    if not center_match:
        missing.append("center")
    if not radius_match:
        missing.append("radius")
    if missing:
        raise ValueError(f"Campos ausentes no LIST: {', '.join(missing)}")

    return CadCircle(
        entity_type="CIRCLE",
        layer=layer_match.group(1).strip(),
        handle=handle_match.group(1).strip(),
        center=(
            float(center_match.group(1)),
            float(center_match.group(2)),
            float(center_match.group(3)),
        ),
        radius=float(radius_match.group(1)),
    )


def parse_input_file(path: str | Path) -> list[CadCircle]:
    """Lê input_exemplo.txt e retorna lista de entidades parseadas."""
    text = Path(path).read_text(encoding="utf-8")
    # MVP 01: um único CIRCLE. Depois expandimos para múltiplos blocos.
    return [parse_circle_block(text)]
