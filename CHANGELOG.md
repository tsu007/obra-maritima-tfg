# Cambios

## 1.5.1 (2026-12-23)

- Emplazamiento confirmado por el estudiante: Cala Cortina, Cartagena. Se retira la nota que lo daba por pendiente.

## 1.5 (2026-12-22)

- Método de Losada y Giménez-Curto y criterios de los apuntes de la UGR para diques en talud y verticales. Nueva orden `calc losada`, probada con un ejercicio de clase.
- Control de calidad de series de oleaje y precauciones en el ajuste de extremos (años incompletos, límite superior de la GEV, T_z frente a T_p).
- Viabilidad del recurso undimotriz como paso previo al dimensionado de los OWC.
- Normativa: ROM 0.5-05 y ROM 2.0-11; situación de la NCSE-02 y del proyecto de norma que la sustituiría.
- Referencias R008-R010 sobre OWC.
- Reglas para usar TFG anteriores, apuntes y resultados propios.
- El índice de `references/estructura_tfg.md` no cambia: está pendiente de la respuesta de los tutores.

## 1.4 (2026-12-22)

- Estructura del TFG rehecha según la guía de redacción de proyectos de la ETSICCP (1.ª edición): memoria y anejos, planos, pliego y presupuestos. Sustituye a la estructura anterior de tipo tesis.
- Índice adaptado a un puerto con OWC, pendiente de aprobación por los tutores.
- Plantillas de progreso y de cuestiones pendientes, y flujos de redacción y auditoría, ajustados a la nueva estructura.

## 1.3 (2026-12-22)

- Sección «Uso en una conversación normal de Claude»: cómo recuperar y entregar `estado_tfg/` sin acceso a la carpeta del TFG.

## 1.2 (2026-12-21)

- Sección «Mejora continua»: registro `estado_tfg/mejoras_skill.md` y recordatorio al cerrar cada sesión.

## 1.1 (2026-12-21)

### Correcciones técnicas
- Serie ROM: la lista anterior asignaba títulos erróneos (p. ej. «ROM 1.0 oleaje», «ROM 2.0 climatología», «ROM 4.0 obras de abrigo»). Sustituida por códigos comprobados en el listado de Puertos del Estado: ROM 0.0-01, 1.0-09, 1.1-18 y 3.1-99.
- EHE-08: derogada por el Código Estructural (RD 470/2021) desde el 10-11-2021. Ya no se presenta como posiblemente vigente.
- Terminología: «oscillating», «pantalán», turbina Wells «autorrectificadora» (no «autoenderezable»), francobordo de la obra frente al de la embarcación, rebase como fenómeno y caudal q, H_1/3 frente a H_m0, cero del puerto y NMMA.
- Presupuesto: secuencia PEM → presupuesto base de licitación → PCA.
- «IEDMT» no identificado: retirado de las fuentes prioritarias y añadido como cuestión pendiente.

### Contenido nuevo
- Metodología: relación periodo de retorno – vida útil – probabilidad (ROM 0.0-01), dispersión lineal, Hudson y van der Meer con sus límites, EurOtop 2018, dique vertical o de cajones (Goda–Takahashi), recurso undimotriz frente a oleaje extremo, IEC TS 62600.
- Titularidad del puerto (estatal o autonómica) como cuestión previa.
- Flujo de preparación de la defensa (el modo existía sin flujo).
- Referencias ya localizadas R001–R007.
- Regla: sin consejos prácticos sin fuente.
- `scripts/tfg.py`: init, marcadores, referencias y calc (dispersión, Hudson, riesgo), con pruebas.

### Estructura
- El estado del proyecto pasa de `project/` (dentro de la skill, se perdía al actualizarla) a `estado_tfg/` en la carpeta del TFG.
- Los datos confirmados del proyecto se mantienen solo en `SKILL.md`.
- Retirada la sección «Skills relacionadas», que citaba skills no instaladas.

## 1.0
- Versión inicial.
