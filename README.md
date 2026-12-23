# obra-maritima-tfg

Skill de Claude Code para el TFG «Proyecto constructivo de puerto deportivo sostenible mediante incorporación de dispositivos OWC de extracción de energía del oleaje» (Cala Cortina, Cartagena; ETSICCP, Universidad de Granada).

Ayuda a estructurar, redactar y revisar el TFG con trazabilidad: no inventa datos ni referencias, marca lo pendiente y lleva el estado entre sesiones.

> Ayuda académica. No sustituye la revisión de los tutores, la normativa oficial ni el juicio profesional.

## Instalación

```bash
git clone https://github.com/tsu007/obra-maritima-tfg.git ~/.claude/skills/obra-maritima-tfg
```

Actualizar: `git -C ~/.claude/skills/obra-maritima-tfg pull`.

## Uso

En la carpeta del TFG, pide a Claude, por ejemplo, «revisa el capítulo de clima marítimo» o «prepara el anejo de cálculo del manto».

Estado del proyecto (una vez por TFG):

```bash
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py init .
```

Crea `estado_tfg/` (progreso, cuestiones pendientes, contexto, registro de referencias y mejoras de la skill) en la carpeta del TFG, fuera de la skill.

Otras órdenes:

```bash
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py marcadores .
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py referencias . --registro estado_tfg/referencias.md
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py calc dispersion --T 8 --h 12
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py calc riesgo --L 50 --P 0.1
python3 ~/.claude/skills/obra-maritima-tfg/scripts/tfg.py calc losada --H 6.4 --T 16 --cot 1.5 --psi 0.06 --rho-r 2350 --rho-w 1025
```

## Estructura

| Carpeta | Contenido |
|---|---|
| `SKILL.md` | Reglas, flujo de trabajo y datos confirmados del proyecto |
| `references/` | Estructura del TFG, normativa, metodología de cálculo, terminología, bibliografía |
| `workflows/` | Redacción, revisión técnica, auditoría de coherencia, referencias, defensa |
| `templates/` | Plantillas de capítulo, anejo de cálculo y registro bibliográfico |
| `plantillas_estado/` | Plantillas que copia `tfg.py init` |
| `scripts/tfg.py` | Herramienta (Python 3.9+, sin dependencias) |

## Pruebas

```bash
python3 -m unittest discover -s tests
```
