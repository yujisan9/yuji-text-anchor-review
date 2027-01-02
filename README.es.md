# Text Anchor Review — Una biblioteca ligera de coincidencia exacta que complementa la búsqueda aproximada

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Versión MIT 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [Sitio oficial](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**Complementar la búsqueda aproximada. Verificar con exactitud. Dejar pendiente si hay dudas.**

Encuentre candidatos con las herramientas de búsqueda o IA que ya utiliza. Antes de confirmar y guardar los resultados, compruebe el texto literal y la posición respecto a la fuente conservada, incluso después de revisar un documento. Mantenga sin confirmar los candidatos inciertos en vez de adivinar o descartarlos.

Text Anchor Review es una biblioteca ligera de Python para esta verificación final. A partir de las instantáneas original y objetivo y de un registro de emisión fiable conservado de forma independiente, comprueba texto literal, posición, unicidad y consistencia del registro según su contrato definido.

- **Búsqueda flexible:** RapidFuzz, `difflib` de Python, extracción por IA (por ejemplo LangExtract) o RAG permiten encontrar candidatos. Esta biblioteca los complementa, no los reemplaza.
- **Confirmar o dejar pendiente (HOLD):** confirmar una posición local únicamente si se cumplen las condiciones exactas. Los candidatos ambiguos, modificados o no verificados quedan para una decisión posterior. HOLD no determina si la información es verdadera.
- **Tamaño reducido:** wheel MIT alpha de 11.398 bytes, sin dependencias externas en tiempo de ejecución y sin servicio de IA externo ni clave API. (0.1.0a4)

Los modelos matemáticos y la verificación formal condicional respaldan algunas reglas de confirmación y propiedades de terminación de los algoritmos internos. No constituyen una demostración completa comprobada por máquina de la implementación de Python. Consulte el contrato y los límites para decidir si se ajustan a su aplicación. Las herramientas citadas son ejemplos de descubrimiento, no integraciones oficiales ni recomendaciones. El flujo recomendado conserva la amplitud de la búsqueda y aplica la verificación estricta donde importa; no implica que las comprobaciones exactas sean siempre inadecuadas en fases anteriores. No verifica la verdad semántica ni autentica fuentes.

## Mantener la ambigüedad pendiente y delegar la decisión

HOLD es un resultado legítimo de revisión, no un fallo. No confirmar una afirmación no resuelta; transmitir el motivo y la evidencia disponible. Una persona, una IA u otro sistema puede decidir, recopilar más información y revisar de nuevo. La aplicación llamante controla ese proceso; no se garantiza ejecución automática ni una respuesta correcta. Un límite de recursos puede impedir evidencia parcial.

Sin posición exacta confirmada, conservar el estado y no inventar un desplazamiento. Una discrepancia, la incertidumbre o un límite no establecen la verdad.

## Fortalezas y límites

| Fortaleza | Límite o fuera de alcance |
| --- | --- |
| Igualdad literal carácter por carácter | Búsqueda difusa, variantes ortográficas y paráfrasis |
| Posiciones locales exactas | Comprensión semántica |
| Relocalización condicional entre instantáneas revisadas | Seguimiento de un ancla cuyo contexto original exacto ha cambiado |
| Recuento completo de ocurrencias superpuestas | Adivinar cuál es el candidato pretendido |
| Comparar identificadores de fuente, huella de instantánea y registro de emisión fiable | Autenticar fuentes, demostrar afirmaciones o establecer la verdad |

## Flujo de trabajo

1. **Descubrimiento:** búsqueda aproximada, extracción IA o RAG encuentra candidatos priorizando amplitud y flexibilidad.
2. **Después del descubrimiento:** quien llama verifica la selección pretendida en el texto original y conserva independientemente un registro de emisión fiable.
3. **Verificación final:** antes de confirmar y guardar, comparar el registro enviado y la instantánea objetivo conforme al contrato exacto.
4. **Confirmar o HOLD:** confirmar una posición local que cumple los requisitos; mantener sin confirmar los candidatos ambiguos, modificados, desconocidos o fuera de presupuesto, para su evaluación posterior.

## Casos de uso

- Deep research y RAG: verificar posiciones locales de citas en texto conservado.
- Gestión de citas y fuentes: comparar identificación de fuente y huellas de instantáneas locales.
- Revisión de documentos y auditoría: relocalizar un contexto sin cambios y único, o dejarlo pendiente.

No utilizar como motor de búsqueda difusa, modelo de similitud semántica, verificador de hechos, servicio de autenticación de fuentes ni buscador universal rápido de subcadenas. Para un único documento sencillo puede bastar la biblioteca estándar de Python.

## Instalación

Requiere Python 3.12 o 3.13. 0.1.0a4 es una versión preliminar alpha MIT, sin cambios de comportamiento en ejecución respecto a 0.1.0a3. Utilice wheel o archivo fuente suministrado en un ambiente aislado. Distribución: `yuji-text-anchor-review`; importación: `text_anchor_review`. Descargue wheel o distribución fuente completa desde la [versión 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4). 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## Ejemplo: descubrimiento amplio, confirmación estricta

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

Salida esperada:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

Quien llama debe comprobar que la identidad de la fuente, el texto plano extraído y el registro de emisión fiable son apropiados e independientemente confiables. Nunca construir el registro fiable a partir de un candidato enviado. La biblioteca no recupera URL, autentica autores ni proporciona un almacén de confianza.

## Contrato y límites

`Source` identifica URL/identificador solicitado, URL/identificador real y ámbito de extracción. `Snapshot` contiene texto plano no vacío e inmutable y su SHA-256 local. `Session.issue(lo, hi, pad=32)` emite un registro de prueba versionado. Los intervalos son semiabiertos, índices de cadenas Python (puntos de código Unicode, no bytes ni grafemas).

Usar `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)` para comparar la emisión independiente y aplicar límites de recursos. `locate(proof)` comprueba una prueba local canónica, pero no que rango/pad corresponda a la selección emitida independientemente ni aplica esos límites.

Un cuerpo sin cambios de la misma fuente conserva la selección original. En caso contrario, el contexto original exacto debe ser único tanto en el original como en el objetivo y el término seleccionado debe coincidir exactamente. No se normaliza, repara espacios ni realiza búsqueda difusa.

| Resultado | Significado |
| --- | --- |
| SAME_BODY | Mismo cuerpo original y selección |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | Contexto exacto único; posición local confirmada |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | Contexto insuficiente o ambiguo |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | Contexto exacto original no encontrado |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | Identidad de fuente u objetivo no verificados |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | Registro independiente no coincide o límites excedidos |

Tipos o intervalos fuera del contrato pueden generar excepciones. Los límites de caracteres no equivalen a límites generales de tiempo CPU/RSS ni cubren la adquisición previa o creación de instantáneas. Excepciones, estados no confirmatorios y entradas faltantes son no confirmados, no pruebas de falsedad.

**Una coincidencia exacta no equivale a verdad semántica ni prueba de procedencia.** Si el contexto idéntico fue copiado en otro lugar y cambió el referente pretendido, la relocalización local puede funcionar. No hay garantía de comprobación de firmas, autenticidad, respaldo de afirmaciones, seguridad de todas las entradas ni identidad semántica.

## Filosofía de diseño: distinguir seguridad y terminación

Text Anchor Review surgió de la investigación de un motor de deep research desarrollado de forma independiente para la búsqueda musical y la generación de playlists.

- **Seguridad (evitar confirmaciones erróneas):** definir qué condiciones justifican confirmar; si no se pueden establecer, devolver HOLD.
- **Terminación:** el motor original utiliza dos criterios alternativos de convergencia: natural, evaluada a partir del progreso y los nuevos descubrimientos; y matemática, evaluada según condiciones de finalización definidas matemáticamente.

La regla del motor es OR: **STOP cuando se establece la convergencia natural o la matemática.** Una sola ronda sin nuevos descubrimientos, una fuente no disponible o un HOLD individual no constituyen por sí mismos evidencia de convergencia.

**Dejar pendiente si hay incertidumbre; detener al establecerse la convergencia.**

Es el contexto de diseño, no una funcionalidad de este paquete. Text Anchor Review verifica localmente de forma exacta y proporciona estados HOLD; no decide la convergencia de toda la investigación. La terminación de su correspondencia interna de texto finito es un asunto independiente de verificación matemática condicional, descrito a continuación. Se investigan y desarrollan otras bibliotecas independientes.

## Verificación formal — alcance establecido

Modelos matemáticos, condiciones verificadas por máquina y pruebas de regresión independientes respaldan la verificación exacta. Se trata de **verificación formal parcial y condicional**, no una demostración completa de la biblioteca Python. El núcleo de la versión MIT 0.1.0a4 es idéntico byte a byte al estudiado.

| Área | Evidencia y alcance |
| --- | --- |
| Corrección, completitud y unicidad | Condiciones de modelo para coincidencia local exacta, relocalización única y exclusión mutua confirmación/HOLD bajo el contrato |
| Terminación interna y cómputo de ocurrencias | Lemas locales KMP de longitud finita arbitraria, invariantes de prefijo/retroceso, partición de ventanas y control abstracto comprobados con Z3; composición por inducción matemática. Cotas de complejidad condicionales; no hay cota lineal incondicional para la búsqueda mixta |
| Correspondencia con el código Python | Rutas reales seleccionadas derivadas del AST y transiciones de bucle, refinamiento limitado con supuestos explícitos sobre primitivas e inicialización válida |
| Contraejemplos y regresión | Mutaciones deliberadas y resultados independientes; 4.227.552 ejecuciones normales en Python 3.12/3.13 sin discrepancias observadas. Pruebas finitas no demuestran todas las entradas |

Comprobaciones iniciales: 117 obligaciones, condición negada 92 UNSAT, 23 SAT (alcanzabilidad o controles de contraejemplo), 2 UNKNOWN. Longitud general: 54 obligaciones locales UNSAT, otras cuatro de control abstracto comprobadas con cláusulas de Horn restringidas. Rutas de salida AST: 20 UNSAT, 40 SAT (alcanzabilidad y mutaciones incluidas), 1 UNKNOWN. Refinamiento de búsqueda/control a nivel fuente: 51 UNSAT (46 no vacuas, cinco rutas inalcanzables), 17 SAT (16 mutaciones detectadas, un supuesto abstracto faltante). No son cantidades de pruebas sumables. UNSAT significa insatisfacibilidad de la condición negada bajo el modelo y supuestos; SAT y UNKNOWN no son éxitos de demostración. Algunos supuestos se validaron con testigos explícitos. Solucionador y modelo forman parte de la base de confianza.

**Limitaciones:** texto inmutable válido, Source/Snapshot/Session bien inicializados, registros fiables conservados independientemente, semántica supuesta de funciones incorporadas de Python, Unicode, arrays, expresiones regulares, hash y cachés, recursos finitos disponibles. No se han establecido equivalencia completa implementación/VM, corrección general de la traducción AST, comprobación independiente del núcleo de cada objeto de prueba ni cotas incondicionales de recursos en el peor caso. No prueba ausencia de colisiones SHA-256, autenticidad, identidad semántica o verdad. No afirma que la competencia carezca de verificación formal.

## Resultados de medición y reservas

MIT alpha 0.1.0a4 wheel: 11.398 bytes (aprox. 11 KB), fuentes completas 22.413 bytes. Sin dependencias externas de ejecución, servicio IA externo ni clave API. Versión preliminar; licencia anterior a3 sin cambios.

Regresiones anteriores con el mismo contrato: 4.227.552 ejecuciones normales en CPython 3.12/3.13, cero discrepancias observadas (2.113.776 por intérprete, no 4,2 millones de documentos reales distintos). Entradas sintéticas, referencias independientes, alteraciones de emisión y contraejemplos. Verificaciones con supuestos explícitos; implementación y primitivas no demostradas universalmente.

Carga sintética de repeticiones densas: 65.536 caracteres repetidos, 64.513 ocurrencias objetivo superpuestas; **recuento completo**, misma salida completa que un bucle superpuesto simple de `str.find` de la biblioteca estándar:

| Entorno | Biblioteca / estándar, mediana |
| --- | --- |
| Python 3.12 (anterior) | 16,90 / 217,69 ms |
| Python 3.13 (anterior) | 15,93 / 165,82 ms |
| MIT a4 Python 3.12.16 | 16,42 / 206,49 ms (12,57x) |
| MIT a4 Python 3.13.5 | 14,44 / 147,75 ms (10,23x) |

a4: instantáneas preconstruidas, cinco lotes alternos de tres consultas. Instalación limpia de la versión descargada externamente: 40/40 pruebas aprobadas por intérprete. La afirmación de rendimiento se limita a ese escenario denso de salida completa y no es una garantía. Si solo se necesita estado y posición, Python sencillo puede ser más rápido. No se afirma novedad, superioridad universal de velocidad ni adopción de mercado. `benchmarks/compare_full.py` incluido en las fuentes permite repetir mediciones tras instalar; reporta tiempo, comparación del mismo contrato, versión y tamaño. Los resultados pueden variar. El corpus privado de investigación no se distribuye.

## Opcional: combinar con LangExtract (ejemplo independiente)

[LangExtract](https://github.com/google/langextract) identifica candidatos de extracción y los alinea con el texto fuente. Incluso desactivando coincidencia difusa/parcial, coincidencia exacta de tokens no implica igualdad literal de caracteres (mayúsculas y espacios). Es una diferencia de contrato, no un defecto.

Para un documento bastan a menudo comprobar límites y comparar porciones de cadenas Python. Para documentos revisados y registros independientes, esta biblioteca añade una etapa de verificación exacta. Un candidato no es un comprobante fiable: validar primero límites, texto y selección pretendida; luego guardar el registro independientemente. Si aparece varias veces sin selección autorizada, dejar sin confirmar.

Las fuentes completas incluyen `examples/langextract_example.py`, con el Resolver real de LangExtract 1.7.3 y salida JSON fija (sin llamada LLM). Instalar aparte `python -m pip install langextract==1.7.3`, instalar el wheel, extraer las fuentes y ejecutar `python examples/langextract_example.py` desde la raíz. LangExtract no es dependencia de ejecución. Salida:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

En Python 3.12.16 controlado, el filtro de candidatos coincidió con un oráculo independiente por cortes de cadena en 212/212 casos sintéticos para cada una de dos políticas Resolver (65 posiciones literales únicas confirmadas, 139 pendientes, ocho no recuperadas del candidato); no son 212 extracciones aceptadas. De 150 revisiones, cuatro se dejaron pendientes antes de emitir; en las otras 146/146 ambas implementaciones (biblioteca y Python estándar con contrato completo) coincidieron con el oráculo (71 confirmaciones, 75 no confirmaciones). Ocho mutaciones intencionales de rango/cuerpo inválidos rechazadas. También se ejercitó la API pública `lx.extract` con un modelo local de salida fija. No se han establecido precisión real de LLM ni adopción independiente en producción. Python estándar puede sustituir el contrato; la ventaja es una interfaz pequeña, empaquetada y probada.

Ejemplo no oficial, probado independientemente; no integración, asociación ni recomendación de Google. LangExtract tiene su propia [licencia Apache-2.0](https://github.com/google/langextract/blob/main/LICENSE); no redistribuimos código suyo ni cambiamos su licencia.

## Licencia y comentarios

Desde **0.1.0a4**, [Licencia MIT](https://opensource.org/license/mit) (SPDX: MIT); uso comercial/no comercial, modificación, redistribución, sublicencia y venta bajo sus términos, incluida conservación de avisos de derechos y permiso. Véase LICENSE y NOTICE. Solo el software publicado y documentación asociada; no otros proyectos ni activos. 0.1.0a3 conserva PolyForm Noncommercial 1.0.0; utilizar 0.1.0a4 para distribución MIT.

Dirección y lanzamiento: Yuji Library Project, desarrollo y validación con asistencia de IA. No implica respaldo o afiliación de terceros. Para errores: ejemplo sintético mínimo, versión Python, estado esperado/real y reproducibilidad. No publicar documentos confidenciales, credenciales ni información personal.

**Yuji Library Project**

*Ligera. Exacta. Diseñada para complementar, no reemplazar.*
