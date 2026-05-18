# AGENTS.md — Regras do MVP Fênix

Este repositório é um MVP local mínimo do Tempo Engine / ESPP.

## Objetivo

Provar o fluxo mínimo:

```text
AutoCAD LIST → parser → regras explícitas → script Python → Blender
```

## Proibições nesta fase

Não adicionar:

- Flask
- API
- SaaS
- HTML
- banco de dados
- autenticação
- cloud
- interface complexa
- dependências externas
- reestruturação grande

## Regra fundamental

O sistema não deve inferir geometria não solicitada.

Se a regra não pedir transparência, não aplicar transparência.
Se a regra não pedir rotação, não aplicar rotação.
Se a regra não pedir boolean, não aplicar boolean.

## Nome arquitetônico x entidade CAD

Entidades CAD são apenas origem dos dados:

- `CIRCLE`
- `LWPOLYLINE`
- `POLYLINE`
- `LINE`

O nome do objeto gerado deve representar o volume arquitetônico ou geométrico resultante:

- `COLUNA_CILINDRO`
- `PILAR_CILINDRICO`
- `LAJE_RETANGULAR`
- `ALVENARIA_EXTRUDADA`
- `VIDRO_TRANSPARENTE`
- `CUT_SUBTRATOR`

Exemplo correto:

```text
CIRCLE 2D → COLUNA_CILINDRO 3D
```

## Não alterar tempo_engine.py

Nesta fase, `tempo_engine.py` é considerado validado.

O parser e o generator devem se adaptar ao `tempo_engine.py`, não o contrário.
