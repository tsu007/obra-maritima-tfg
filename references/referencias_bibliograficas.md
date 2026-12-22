# Referencias bibliográficas

## Principios

- Cita solo fuentes utilizadas.
- No incluyas una referencia que no puedas localizar.
- No inventes DOI, ISBN, páginas ni fechas.
- Distingue fuente primaria, norma, guía técnica, artículo y página web.
- Registra la fecha de consulta en fuentes web.
- Mantén un identificador interno para cada referencia.

## Estilo

Si la UGR o la ETSICCP especifican un estilo, aplícalo de forma uniforme. Si no, adopta APA 7 o IEEE de manera coherente y declara la elección.

### APA 7, ejemplos de estructura

Libro:

Apellido, A. A. (Año). *Título en cursiva* (edición). Editorial.

Artículo:

Apellido, A. A., y Apellido, B. B. (Año). Título del artículo. *Nombre de la revista*, volumen(número), páginas. DOI

Norma:

Organismo. (Año). *Título de la norma* (referencia). Editorial o institución.

Página web:

Autor u organismo. (Año, día de mes). *Título de la página*. Nombre del sitio. URL

### IEEE, ejemplo de estructura

[1] A. A. Apellido, *Título del libro*, ed. Ciudad: Editorial, Año.

[2] A. A. Apellido, "Título del artículo," *Revista*, vol. X, no. Y, pp. Z-Z, Año.

## Verificación

Para cada referencia comprueba:

1. Autoría.
2. Año.
3. Título exacto.
4. Revista, editorial o institución.
5. Volumen, número y páginas.
6. DOI o URL.
7. Acceso efectivo al contenido.
8. Correspondencia entre la cita y la afirmación.

Si falla un campo, marca la referencia como incompleta.

## Fuentes prioritarias

### Puertos del Estado

- Recomendaciones ROM.
- Guías técnicas.
- Datos de oleaje y nivel del mar.
- Documentación de la Red Marítima.

### MITECO

- Información litoral.
- Estrategias y planes de costa.
- Cartografía y datos ambientales.
- Normativa y trámites ambientales.

### CEDEX

- Publicaciones técnicas.
- Estudios de clima marítimo.
- Documentación de ensayos y modelización.

### Otras fuentes del emplazamiento

- Autoridad Portuaria de Cartagena y Comunidad Autónoma de la Región de Murcia: planos, estudios y planeamiento.
- Grupos de investigación en hidráulica marítima, como el de los tutores en la UGR: tesis y artículos sobre la zona o sobre OWC.

### Artículos científicos

Prioriza revistas revisadas por pares sobre:

- OWC y energía del oleaje;
- hidráulica marítima;
- estabilidad de diques;
- rebase;
- transporte litoral;
- clima marítimo.

## Referencias ya localizadas

Comprobadas el 2026-12-21 (existencia y datos básicos; falta comprobar la edición exacta que se cite y la página):

| ID | Referencia | Fuente |
|---|---|---|
| R001 | Puertos del Estado. ROM 0.0-01. Procedimiento general y bases de cálculo en el proyecto de obras marítimas y portuarias. | https://www.puertos.es/en/services/publications/recommendation-maritime-works |
| R002 | Puertos del Estado. ROM 1.0-09. Recomendaciones del diseño y ejecución de las obras de abrigo. Parte 1.ª: bases y factores para el proyecto. Agentes climáticos. | Ídem |
| R003 | Puertos del Estado. ROM 1.1-18. Recomendaciones para el proyecto de construcción de diques de abrigo. | https://widispe.puertos.es/rom/storage/public/docROM/ROM%201_1-18.pdf |
| R004 | Puertos del Estado. ROM 3.1-99. Proyecto de la configuración marítima de los puertos; canales de acceso y áreas de flotación. | Listado oficial ROM |
| R005 | EurOtop (2018). Manual on wave overtopping of sea defences and related structures. 2.ª ed. | https://overtopping-manual.com/ |
| R006 | Real Decreto 470/2021, de 29 de junio, por el que se aprueba el Código Estructural. BOE de 10 de agosto de 2021. | https://www.boe.es/eli/es/rd/2021/06/29/470 |
| R007 | IEC TS 62600-101:2024. Marine energy – Part 101: Wave energy resource assessment and characterization. Ed. 2.0. | Catálogo IEC |

Comprobadas el 2026-12-22 en el propio documento:

| ID | Referencia | Fuente |
|---|---|---|
| R008 | Molina-Salas, A., Hatafi, R., Huertas-Fernández, F., Clavero, M., y Moñino, A. (2024). Assessment of heat and entropy balance of an OWC wave energy converter. *Journal of Cleaner Production*, 434, 140316. | https://doi.org/10.1016/j.jclepro.2023.140316 |
| R009 | Molina-Salas, A., Clavero, M., y Moñino, A. (2025). Energy production and emergy-based sustainability of an off-shore Oscillating Water Column power plant. *Journal of Cleaner Production*, 513, 145639. | https://doi.org/10.1016/j.jclepro.2025.145639 |
| R010 | Ciappi, L., Cheli, L., Simonetti, I., Bianchini, A., Manfrida, G., y Cappietti, L. (2020). Wave-to-Wire Model of an Oscillating-Water-Column Wave Energy Converter and Its Application to Mediterranean Energy Hot-Spots. *Energies*, 13(21), 5582. | https://doi.org/10.3390/en13215582 |

Los tutores son coautores de R008 y R009. Los datos de producción de R009 corresponden a la costa de Carchuna (Granada) y los de R010 a Toscana y Cerdeña: no los apliques a Cartagena.

Los autores de EurOtop y de las ROM deben tomarse de la portada del documento descargado, no de memoria.

## Registro de referencias

Lleva el registro del TFG en `estado_tfg/referencias.md` con este formato. Cita en el texto con el identificador entre corchetes, por ejemplo `[R003]`, hasta generar la bibliografía final; `scripts/tfg.py referencias` cruza citas y registro.

| ID | Autor | Año | Título | Tipo | DOI/URL | Verificada | Uso |
|---|---|---|---|---|---|---|---|
| R001 | Puertos del Estado | | ROM 0.0-01 | Norma | | No | |
