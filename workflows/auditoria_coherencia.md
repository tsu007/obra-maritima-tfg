# Flujo de auditoría de coherencia

## Activación

Úsalo antes de entregar un capítulo o el documento completo.

## Matriz de comprobación

| Elemento | Comprobación | Estado |
|---|---|---|
| Unidades | Sistema coherente en todo el documento | |
| Símbolos | Definidos y usados de forma uniforme | |
| Documentos y anejos | Numeración continua; los no desarrollados figuran como «No procede» | |
| Ecuaciones | Numeración y referencias correctas | |
| Figuras | Numeradas, citadas y con fuente | |
| Tablas | Numeradas, citadas y con unidades | |
| Referencias cruzadas | Todas resuelven | |
| Bibliografía | Todas las citas aparecen y viceversa | |
| Memoria | Objeto y solución coherentes con los anejos; cifras coincidentes | |
| Presupuesto | Coherente con planos, mediciones, pliego y portada | |
| Planificación | Coherente con fases y presupuesto | |
| Toponimia | Nombre del emplazamiento uniforme | |
| Cotas | Todas referidas al mismo cero, o convertidas | |
| Normativa | Sin normas derogadas citadas como vigentes (p. ej. EHE-08) | |
| Marcadores | Ninguno pendiente en la versión de entrega | |
| Resumen | Coherente con el contenido, si se exige | |

## Procedimiento

1. Ejecuta `scripts/tfg.py marcadores` y `scripts/tfg.py referencias` sobre la carpeta del TFG y parte de sus resultados.
2. Recorre los cuatro documentos y los anejos, en el orden de `references/estructura_tfg.md`.
3. Registra cada incidencia con ubicación exacta.
4. Distingue error, omisión e inconsistencia.
5. Propón una corrección concreta.
6. Actualiza el estado en `estado_tfg/progreso.md`.

## Cierre

No declares el documento coherente si quedan referencias rotas, unidades mezcladas o resultados sin verificar.
