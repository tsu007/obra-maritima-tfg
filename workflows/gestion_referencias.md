# Flujo de gestión de referencias

## Activación

Úsalo cuando el estudiante pida buscar, ordenar, citar o revisar bibliografía.

## Pasos

1. Identifica la afirmación que necesita respaldo.
2. Busca fuentes primarias o técnicas.
3. Verifica existencia y datos bibliográficos.
4. Registra la referencia en `estado_tfg/referencias.md` con un identificador `R###`.
5. Comprueba que la cita coincide con la afirmación.
6. Añade la referencia a la bibliografía.
7. Revisa duplicados y estilo.
8. Ejecuta `python3 <skill>/scripts/tfg.py referencias <carpeta_del_tfg> --registro estado_tfg/referencias.md` y resuelve lo que señale.

## Búsqueda

Prioriza:

- Puertos del Estado;
- ROM;
- MITECO;
- CEDEX;
- revistas revisadas por pares;
- documentación oficial del emplazamiento.

## Prohibiciones

- No inventes DOI.
- No atribuyas afirmaciones a autores sin leer la fuente.
- No incluyas referencias decorativas.
- No mezcles estilos de cita.

## Salida

Entrega una tabla con:

- cita en el texto;
- referencia completa;
- estado de verificación;
- afirmación respaldada;
- observaciones.
