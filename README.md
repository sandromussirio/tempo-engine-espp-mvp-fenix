# Tempo Engine / ESPP — MVP Fênix

MVP local mínimo para provar o fluxo:

```text
AutoCAD LIST 2D
+ regras adicionais explícitas
→ script Python gerado
→ Blender
→ geometria 3D coerente
```

## Ideia central

O ESPP não é um script de Blender. O ESPP é um protocolo para transformar dados espaciais 2D em instruções geométricas executáveis.

O Blender é apenas o ambiente inicial de validação.

## Primeira prova do MVP

A primeira prova usa uma entidade 2D do AutoCAD:

```text
CIRCLE
```

Mas o resultado arquitetônico gerado não deve se chamar `CIRCLE`, porque `CIRCLE` é apenas a entidade 2D original.

No MVP, essa entidade será transformada em:

```text
COLUNA_CILINDRO
```

Ou seja:

```text
CIRCLE 2D + base_z + extrude + rgb → COLUNA_CILINDRO 3D
```

## Arquivos

```text
tempo-engine-espp-mvp-fenix/
│
├── README.md
├── AGENTS.md
├── input_exemplo.txt
├── parser_list.py
├── generator.py
├── tempo_engine.py          # copiar manualmente o arquivo validado antigo
│
├── generated/
│   └── MVP_01_gerado.py     # criado pelo generator.py
│
└── tests/
    └── teste_01_coluna_cilindro.py
```

## Como usar

1. Copie seu `tempo_engine.py` validado para esta pasta.
2. Abra o terminal nesta pasta.
3. Rode:

```bash
py generator.py
```

4. O arquivo será criado em:

```text
generated/MVP_01_gerado.py
```

5. Abra esse script no Blender e rode.

## Regra de ouro

O motor não deve inferir livremente.

Ele só aplica o que estiver explícito nas regras:

- `base_z`
- `extrude`
- `rgb`
- `role`
- transparência, quando houver
- rotação, quando houver
- boolean/CUT, quando houver

Nada de adivinhação geométrica.
