"""
teste_01_coluna_cilindro.py

Teste manual mínimo.
Rode primeiro `py generator.py` na pasta raiz.
Depois abra `generated/MVP_01_gerado.py` no Blender e execute.

Resultado esperado:
- Um cilindro/coluna criado a partir de CIRCLE 2D do AutoCAD LIST.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATED = ROOT / "generated" / "MVP_01_gerado.py"

if GENERATED.exists():
    print("OK: arquivo gerado encontrado:", GENERATED)
else:
    print("ERRO: rode primeiro py generator.py")
