# Normativa técnica y comprobación de vigencia

## Regla principal

No asumas que una norma sigue vigente por aparecer en un TFG anterior. Antes de citar una edición, comprueba:

- título completo;
- organismo emisor;
- número o referencia;
- año o edición;
- estado de vigencia;
- posibles modificaciones o sustituciones;
- ámbito de aplicación.

Si no se ha verificado, escribe `[NORMATIVA PENDIENTE DE VERIFICACIÓN]`.

## Marco portuario y marítimo

### Recomendaciones ROM

La serie ROM (Recomendaciones para Obras Marítimas) de Puertos del Estado es la referencia técnica española para el proyecto de obras marítimas y portuarias. No es de obligado cumplimiento salvo que un pliego o una administración la exija. Se organiza en series (0 generales, 1 obras de abrigo, 2 obras interiores, 3 configuración, 4 pavimentos, 5 medio ambiente).

Comprobadas en el listado oficial de Puertos del Estado (consulta 2026-12-21):

| Código | Título abreviado | Uso en este TFG |
|---|---|---|
| ROM 0.0-01 | Procedimiento general y bases de cálculo en el proyecto de obras marítimas y portuarias | Vida útil, probabilidad de fallo, estados límite |
| ROM 1.0-09 | Diseño y ejecución de las obras de abrigo, parte 1: bases y factores de proyecto, agentes climáticos | Clima marítimo y agentes de diseño de los diques |
| ROM 1.1-18 | Proyecto de construcción de diques de abrigo | Dimensionado de diques |
| ROM 3.1-99 | Configuración marítima de los puertos; canales de acceso y áreas de flotación | Bocana, canal de acceso, dársenas |

Localizadas en la web de Puertos del Estado (consulta 2026-12-22):

| Código | Título abreviado | Uso en este TFG |
|---|---|---|
| ROM 0.5-05 | Recomendaciones geotécnicas para obras marítimas y portuarias (sustituye a la 0.5-94) | Geotecnia y cimentación |
| ROM 2.0-11 | Proyecto y ejecución de obras de atraque y amarre | Pantalanes y muelles |

La ROM 0.4-95 (Acciones climáticas II: Viento) es un documento de 1995, aportado por el estudiante. No se ha confirmado su situación actual: el catálogo en inglés de Puertos del Estado la marca como «Not published». `[NORMATIVA PENDIENTE DE VERIFICACIÓN]`

Otras ROM que pueden aplicar (acciones, oleaje del litoral español, pavimentos, calidad de aguas): consulta su código y edición en el listado oficial antes de citarlas. `[NORMATIVA PENDIENTE DE VERIFICACIÓN]`

No cites una ROM concreta sin comprobar su título, edición y aplicabilidad al caso. La serie se ha revisado en distintas fechas y algunas recomendaciones antiguas conviven con versiones nuevas.

Fuente: https://www.puertos.es/en/services/publications/recommendation-maritime-works

### Puertos del Estado

Puede aportar:

- recomendaciones técnicas;
- bases de datos de oleaje y nivel del mar;
- criterios de diseño portuario;
- guías de obras marítimas;
- redes de medida: boyas de aguas profundas (REDEXT), boyas costeras (REDCOS), mareógrafos (REDMAR) y puntos de retroanálisis (SIMAR).

Identifica las estaciones y puntos más próximos a La Cortina en el portal de datos de Puertos del Estado y regístralos en `estado_tfg/contexto_proyecto.md`. `[PENDIENTE: estaciones de oleaje y nivel del mar usadas]`

Toda descarga de datos debe registrar estación, periodo, frecuencia, calidad y fecha de consulta.

### MITECO

Puede aportar:

- información litoral;
- estrategias de gestión integrada de costas;
- datos ambientales;
- normativa de evaluación ambiental;
- cartografía y servicios geográficos.

### CEDEX

Puede aportar:

- estudios de clima marítimo;
- publicaciones técnicas;
- ensayos y modelización física;
- bases de datos y documentación de referencia.

## Marco estructural

### Hormigón y acero estructural

El Código Estructural (Real Decreto 470/2021, de 29 de junio, BOE de 10 de agosto de 2021) derogó la EHE-08 y la EAE con efectos desde el 10 de noviembre de 2021. Se publicó una corrección de errores en el BOE de 2 de febrero de 2024. Para un proyecto redactado ahora, el marco aplicable es el Código Estructural. No cites la EHE-08 como vigente; si se usa por comparación o porque lo pide la guía, dilo.

Fuentes: https://www.boe.es/eli/es/rd/2021/06/29/470 y https://www.boe.es/eli/es/rd/2021/06/29/470/corrigendum/20240202

Comprueba en el Código Estructural:

- resistencias características;
- coeficientes parciales;
- clase de exposición en ambiente marino y recubrimientos;
- durabilidad;
- fisuración;
- comprobaciones de servicio.

### Código Técnico de la Edificación

El CTE puede resultar aplicable a edificaciones portuarias, locales técnicos o instalaciones auxiliares, no a todos los elementos marítimos. Justifica qué documentos básicos se aplican y cuáles no.

### Acciones y seguridad estructural

Comprueba la normativa aplicable a:

- acciones permanentes y variables;
- acciones del oleaje;
- sismo (ver «Norma sismorresistente»);
- viento;
- empuje del terreno;
- empuje hidrostático;
- combinaciones de acciones.

### Norma sismorresistente

Cartagena es zona con aceleración sísmica no despreciable.

- NCSE-02 (Real Decreto 997/2002, de 27 de septiembre, BOE de 11 de octubre de 2002): parte general y edificación.
- Existe un proyecto de real decreto para una nueva norma (NCSR) que derogaría la NCSE-02 y la NCSP-07. En la búsqueda del 2026-12-22 no se encontró su publicación en el BOE.

Comprueba en el BOE la situación en la fecha de entrega y justifica qué norma se aplica a una obra marítima. `[NORMATIVA PENDIENTE DE VERIFICACIÓN]`

Fuentes: https://www.boe.es/eli/es/rd/2002/09/27/997 y https://technical-regulation-information-system.ec.europa.eu/es/notification/23656/text/D/ES

## Marco ambiental

La evaluación ambiental y la protección del dominio público marítimo-terrestre pueden verse afectadas por:

- legislación estatal de costas (Ley de Costas y su Reglamento General);
- legislación de evaluación ambiental;
- normativa autonómica de la Región de Murcia;
- evaluación ambiental;
- Red Natura 2000;
- vertidos y dragados;
- gestión de residuos.

Cita estas leyes por su número, fecha y última modificación consolidada en el BOE. `[NORMATIVA PENDIENTE DE VERIFICACIÓN]`

No afirmes la necesidad o exención de un trámite ambiental sin revisar el caso concreto.

## Titularidad del puerto

El régimen jurídico del puerto deportivo depende de si el emplazamiento queda en la zona de servicio de un puerto de interés general (Autoridad Portuaria de Cartagena, legislación estatal de puertos) o es competencia autonómica (legislación de puertos de la Región de Murcia). No lo des por supuesto. `[PENDIENTE: titularidad y régimen del puerto en La Cortina]`

## Tecnología OWC

No existe una única norma española que resuelva el diseño completo de un OWC. La justificación puede apoyarse en:

- literatura técnica revisada;
- la serie IEC TS 62600 sobre energía marina, en particular IEC TS 62600-101 (evaluación y caracterización del recurso undimotriz; edición 2.0 de 2024) y IEC TS 62600-100 (comportamiento de los convertidores). La 62600-101 no está pensada para estimar oleaje extremo: no la uses para el clima de diseño de la obra;
- recomendaciones de diseño hidráulico;
- normativa de equipos mecánicos y eléctricos;
- reglamentación de instalaciones eléctricas (Reglamento Electrotécnico para Baja Tensión y, si procede, alta tensión), comprobando su vigencia;
- criterios de seguridad y mantenimiento.

Distingue entre el comportamiento hidráulico de la cámara, la turbina, el generador y la conexión eléctrica.

## Registro normativo

Cada norma utilizada debe quedar registrada con:

| Campo | Contenido |
|---|---|
| Título | |
| Organismo | |
| Referencia | |
| Edición o año | |
| Vigencia comprobada | Sí / No |
| Ámbito | |
| Uso en el TFG | |
| Fecha de consulta | |
