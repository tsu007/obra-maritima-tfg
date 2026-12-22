# Metodología de cálculo

## Regla general

Todo cálculo debe poder reconstruirse. No aceptes un resultado sin conocer datos, hipótesis, ecuación, unidades y verificación.

## Cadena mínima

1. Objetivo de la comprobación.
2. Estado límite.
3. Periodo de retorno.
4. Datos de entrada.
5. Hipótesis.
6. Modelo o ecuación.
7. Sustitución.
8. Resultado.
9. Unidades.
10. Verificación y conclusión.

## Clima marítimo de diseño

### Datos necesarios

- registro de oleaje;
- altura significativa;
- periodo de pico o periodo medio;
- dirección;
- nivel del mar;
- marea astronómica;
- marea meteorológica;
- viento;
- batimetría.

### Procedimiento

1. Seleccionar la fuente y el periodo de registro.
2. Comprobar la calidad y homogeneidad de la serie.
3. Ajustar una distribución de extremos.
4. Obtener los valores asociados al periodo de retorno.
5. Definir el estado de mar de diseño.
6. Documentar la incertidumbre.

### Control de calidad de una serie (SIMAR o boya)

Comprueba y documenta antes de ajustar nada:

- **Identificación**: código, coordenadas y profundidad del punto, periodo y fecha de descarga. Conserva el archivo original y el script.
- **Variable de periodo**: si la columna es el periodo medio (T_z o T_m) o el de pico (T_p). Valores agrupados en bandas discretas hacen sospechar que es T_p. No los intercambies.
- **Homogeneidad**: busca cambios bruscos de comportamiento en alguna fecha. Pueden deberse a un cambio de modelo o de resolución.
- **Calmas**: con H_s casi nula, el periodo y la dirección pueden carecer de sentido físico. Decide un umbral y justifícalo.
- **Huecos y años incompletos**: un año parcial no aporta un máximo anual válido.

### Ajuste de extremos

- Máximos anuales: usa solo años completos. Con pocos años, compara con excedencias sobre un umbral (POT).
- Compara varias distribuciones y da el intervalo de confianza, no solo el valor central.
- **GEV con límite superior**: con F(x) = exp(−(1 − c·(x − a)/b)^(1/c)) y c > 0, la variable no puede superar a + b/c. Calcula ese límite. Si queda muy cerca del máximo observado, el valor de cálculo apenas crece con el periodo de retorno y puede quedar del lado de la inseguridad. El signo de c depende del programa (SciPy usa este convenio).
- Comprueba que los parámetros que imprime el programa corresponden a la fórmula que muestra.
- El resultado es válido en el punto de datos. Hay que propagarlo hasta la obra.

No adoptes un periodo de retorno sin justificarlo según el tipo de obra, su vida útil y las consecuencias de fallo. La ROM 0.0-01 plantea el proyecto en términos de vida útil y probabilidad conjunta de fallo; el periodo de retorno se deriva de ellas:

P = 1 − (1 − 1/T)^L   ⇔   T = 1 / (1 − (1 − P)^(1/L))

donde L es la vida útil en años y P la probabilidad de excedencia admisible en ese periodo. `scripts/tfg.py calc riesgo` hace la conversión. La vida útil y la probabilidad admisible deben salir de la ROM aplicable o de los tutores, no de un valor típico.

## Transformación del oleaje

Estudia, según proceda:

- asomeramiento;
- refracción;
- difracción;
- rotura;
- fricción;
- interacción con corrientes.

Puede requerirse modelización numérica o ensayos. No sustituyas un modelo de propagación por una regla empírica si la batimetría es compleja.

## Nivel del mar

Define:

- nivel medio;
- marea astronómica;
- marea meteorológica;
- ascenso del nivel del mar, si se justifica;
- nivel de referencia para cotas (cero del puerto o NMMA).

No mezcles cotas referidas a distintos ceros sin conversión explícita. Registra la diferencia entre el cero del puerto y el NMMA y su fuente. `[PENDIENTE: relación cero del puerto – NMMA en Cartagena]`

Para la propagación y la longitud de onda en profundidad reducida usa la relación de dispersión lineal, ω² = g·k·tanh(k·h) (`scripts/tfg.py calc dispersion`).

## Cota de coronación y rebase

La cota de coronación se obtiene a partir del nivel de referencia, el franco y el caudal de rebase admisible.

Variables habituales:

- nivel de diseño;
- run-up;
- rebase medio;
- rebase máximo;
- tolerancia de seguridad;
- condiciones de servicio y de temporal.

Referencia habitual: el manual EurOtop (2.ª edición, 2018), que reúne formulaciones de rebase para taludes, muros verticales y diques mixtos, con sus rangos de validez y recomendaciones de caudal admisible según el uso de la coronación. Su herramienta de cálculo en línea de la primera edición se retiró; existe una red neuronal (EurOtop ANN) basada en la base de datos de ensayos. Fuente: https://overtopping-manual.com/

Debes justificar:

- el criterio de rebase (caudal admisible según uso: peatones en el paseo, embarcaciones atracadas en el trasdós, equipos de los OWC);
- la formulación empleada;
- su rango de validez;
- el efecto de la marea y del oleaje;
- la presencia de OWC y sus aberturas.

No adoptes una cota por analogía con otra obra sin comprobar las condiciones locales.

## Manto principal

El dimensionado puede abordarse mediante formulaciones empíricas o semiempíricas, según el tipo de elemento y las condiciones.

- **Hudson**: M = ρ_r·H³ / (K_D·Δ³·cot α), con Δ = ρ_r/ρ_w − 1. Es sencilla, pero no considera el periodo, la duración del temporal ni la permeabilidad. El valor de K_D y la altura de ola que se introduce (H_s, H_1/10…) dependen de la edición de la fuente; cítala. `scripts/tfg.py calc hudson` aplica la fórmula, no elige K_D.
- **Losada y Giménez-Curto** (método de los apuntes de diques en talud del departamento de la UGR): W = γ_w·R·ψ·H³, con R = S_r/(S_r − 1)³ y S_r = γ_r/γ_w. La función de estabilidad ψ se lee en ábacos según el tipo de pieza, el talud, el criterio de avería y el número de Iribarren, Ir = tan α/√(H/L0). `scripts/tfg.py calc losada` calcula Ir y, con ψ, la masa; no elige ψ. Hipótesis: rotura sobre el talud y no por fondo, e incidencia normal.
- **Van der Meer** (escollera): incluye el número de Iribarren, el daño S, el número de olas N y la permeabilidad nocional P; distingue rotura en voluta y en oscilación. Comprueba el rango de ensayos en la fuente original o en la ROM 1.1-18.

### Criterios de los apuntes de la UGR

Son los que se enseñan en la asignatura (apuntes «Diques en Talud» y «Diques verticales»). Cítalos como apuntes, contrástalos con la ROM 1.1-18 y consulta a los tutores si difieren.

| Aspecto | Dique en talud | Dique vertical |
|---|---|---|
| Altura de ola en ELU | H_max = 1,6·H_s | H_max = 1,8·H_s |
| Periodo | T_z | T_z |
| Rotura por fondo | H/L > 0,14·tanh(k·h) | H/L > 0,11·tanh(k·h) con reflexión total |
| Mantos secundarios | W_i = W_e/15, hasta llegar al núcleo | – |
| Espesor del manto | dos veces el lado del cubo equivalente | – |
| Berma de coronación | A_c ≈ 3/4·H_s; B_c = 2 lados equivalentes | – |
| Espaldón | Martín, Losada y Medina (1999), solo con olas ya rotas | – |
| Presiones | – | Goda, o Takahashi si la ola rompe |

El periodo que piden es T_z: no introduzcas T_p sin convertirlo y justificar la conversión.

Variables habituales:

- altura significativa de diseño;
- densidad del agua;
- densidad del material;
- peso específico sumergido;
- ángulo del talud;
- número de estabilidad;
- daño admisible;
- periodo;
- duración del temporal.

Comprueba:

- aplicabilidad de la formulación;
- tipo de rotura;
- estabilidad de la capa secundaria;
- filtros y núcleo;
- socavación;
- riesgo de rebase;
- colocación y mantenimiento.

## Dique vertical o de cajones

Si los OWC se integran en cajones, la obra de abrigo será probablemente vertical o mixta y los apartados de manto principal solo se aplicarán a la banqueta de cimentación. Para las presiones del oleaje sobre paramentos verticales la formulación de referencia es la de Goda, con las modificaciones de Takahashi para rotura impulsiva. La cámara OWC altera la distribución de presiones: justifica si la formulación sigue siendo aplicable o si hace falta un estudio específico o ensayos. `[VERIFICACIÓN PENDIENTE]`

## Estabilidad frente a deslizamiento

Comprueba el equilibrio entre acciones favorables y desfavorables. Emplea coeficientes parciales de la normativa aplicable.

Debes definir:

- peso propio;
- empuje hidrostático;
- empuje del terreno;
- acciones del oleaje;
- subpresión;
- rozamiento en la base;
- combinación de acciones.

## Estabilidad frente a vuelco

Comprueba el momento estabilizador y el momento volcador respecto al punto crítico. Incluye el efecto de las acciones variables y de la subpresión.

## Hundimiento y capacidad portante

Verifica:

- presión de contacto;
- distribución de tensiones;
- capacidad portante del terreno;
- asientos;
- excentricidad;
- estabilidad global.

## OWC

### Antecedentes

Existen OWC integrados en diques en servicio que sirven de referencia, como la central de Mutriku (Gipuzkoa), con turbinas Wells en un dique de abrigo. Cita sus datos solo desde publicaciones verificadas. `[REFERENCIA PENDIENTE DE VERIFICACIÓN]`

### Viabilidad del recurso

Antes de dimensionar la cámara o la turbina, evalúa el recurso en el emplazamiento: potencia media, reparto de horas por H_s y periodo, y energía anual esperable. Si predominan los estados de mar poco energéticos, dilo y plantea a los tutores el enfoque (producción, instalación demostrativa u otro). No traslades la producción de otro emplazamiento.

El recurso undimotriz (potencia media anual) se caracteriza con criterios distintos a los del oleaje extremo de diseño. No uses el mismo análisis para ambos.

### Comportamiento hidráulico

Estudia:

- geometría de la cámara;
- profundidad de sumergencia;
- volumen de aire;
- frecuencia natural;
- resonancia;
- amortiguamiento;
- eficiencia neumática.

### Turbina y generador

Define:

- rango de caudales;
- presión diferencial;
- velocidad de giro;
- potencia nominal;
- eficiencia;
- control y seguridad.

### Integración estructural

Comprueba:

- empujes hidrostáticos y dinámicos;
- vibraciones;
- fatiga;
- estanqueidad;
- accesibilidad;
- mantenimiento;
- conexión con el dique.

## Verificaciones pendientes

Toda comprobación debe terminar con una de estas etiquetas:

- `VERIFICADO`: datos y cálculo comprobados.
- `VERIFICACIÓN PENDIENTE`: falta un dato, una fuente o una comprobación independiente.
- `NO APLICABLE`: se justifica por qué no procede.

## Salida esperada de un anejo

Cada anejo debe contener:

- objeto;
- normativa;
- datos de partida;
- hipótesis;
- cálculo;
- resultados;
- comprobaciones;
- limitaciones;
- referencias.
