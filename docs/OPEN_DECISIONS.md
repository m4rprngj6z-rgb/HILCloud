# Decisiones abiertas y pendientes

Lista viva de lo que falta decidir o cerrar en HILCloud. Se revisa al iniciar cada chat y al cerrar cada corte.
Cuando algo se decide: se mueve a "Decididas" con fecha y quién lo decidió, y la regla se escribe donde vive
(REGLAS_ETL, CLAUDE.md, datos o tests/test_decisiones.py).

Última actualización: 10 nov 2026 (Claude, a partir de handoffs, bitácora, capacitaciones y el chat "Harvey AI y Gentera").

## 1. Decisiones abiertas

Cosas que necesitan una decisión de Tony (o de quien se indica) antes de poder ejecutarse.

| # | Decisión | Contexto | Propuesta sobre la mesa | Decide | Antes de |
|---|---|---|---|---|---|
| D1 | Coordinador y expertos de la sesión de Workflow del jue 12 nov 13:00 | Sigue como "Propuesta" en data/capacitaciones.json. Tema: publicar y compartir | Coordina Jean Cub; expertos Aaron Raya y Leslie Espinoza | Tony | Mié 11 nov |
| D2 | ¿Se dio la sesión de Assistant del 5 nov? | De eso depende si sale su encuesta | Si no se dio, solo sale la encuesta de RL | Tony | Hoy |
| D3 | Champion suplente de GC | Alejandra Mireles fuera del 3 al 24 nov | Gabriel Juárez | Tony | Corte del 13 nov |
| D4 | Fecha límite de los paquetes de sustento 2027 por Champion | El "viernes 13 nov" lo puso Claude, no Tony. Además, ¿a quién se le manda el de GC? | Vie 13 nov; GC a Gabriel Juárez | Tony | Ya |
| D6 | ¿Se usa la lista de candidatos de licencias de octubre? | 11 candidatos (3 cortesías). Va contra el argumento de inequidad del correo de Fibi. César Berelleza va en ascenso (1 a 20) | Guardarla como último recurso; si se usa, empezar por las cortesías | Tony / Fibi | Sesión de KPIs de noviembre |
| D7 | KPI 2 de ENN en Notion (7 a 2 abogados externos) | Tony: "no tiene sentido". Sigue en Notion como real de sep 2026 | Corregir la nota en Notion (decir a Tony el cambio exacto antes) | Tony | Sin fecha |
| D8 | Línea base del KPI 8 de PLD | Wave dice 8 h; la medición de sep dice 67 min sin Harvey. El sustento ya usa 67 min | Anotar en Notion que la base medida es 67 min | Tony | Sin fecha |
| D9 | Registrar en Notion los 400 expedientes al mes de ENN | Estimado de Tony (9 nov); hoy solo vive en data/sustento_casos.json | Agregarlo como nota del KPI 1 | Tony | Sin fecha |
| D10 | Criterio para que Karla evalúe a su equipo | El uso de Harvey es objetivo de desarrollo de su equipo (30 oct) | Pendiente de propuesta | Tony | Sin fecha |
| D11 | ¿Infografía del corte de caja automática en cada corte, y como portada? | Existe presentaciones/infografia_corte (6 nov) | Pendiente | Tony | Sin fecha |
| D12 | Cápsulas exprés de 10 min por área | Propuesta de Claude (30 oct), sin decisión | Empezar con Champions | Tony | Sin fecha |
| D13 | Dirección visual de las insignias | Karla agregó algo (30 oct) | Pendiente | Tony | Sin fecha |
| D14 | Excepción de Juan Miguel Gálvez (GC), trabajo presencial | No se registra hasta que Tony dé fechas; Alejandra lo resuelve | Esperar fechas | Tony | Sin fecha |

## 1b. Decididas recientes

| # | Decisión | Decidió | Dónde vive |
|---|---|---|---|
| D5 | Cortesías de Karla (George Chirinos, Diana Castillo, Oscar Martínez): se retiran las licencias | Tony, 20 nov 2026 (avisos 30 nov) | data/roster.json (baja_decidida), tests/test_decisiones.py; ejecución en Harvey pendiente |

## 2. Pendientes con fecha

| # | Pendiente | Responsable | Fecha |
|---|---|---|---|
| P1 | Enviar encuestas de Assistant (si se dio) y RL; luego marcar "enviada" en capacitaciones.json y anotar en bitácora | Tony; Claude registra | Mar 10 nov |
| P2 | Subir a GitHub los 12 commits del 9 y 10 nov (bundle hilcloud_9nov.bundle) | Tony | Ya |
| P3 | Champions entregan KPIs (mensaje enviado el 10 nov) | Champions | Mar 17 nov |
| P4 | Paquetes de sustento 2027 de vuelta, con lo amarillo completo | Champions | Ver D4 |
| P5 | Corte 9-13 nov con los exports | Claude | Vie 13 nov |
| P6 | Horarios de las sesiones individuales de Harvey con directivos | Tony / Aida | Jue 19 nov |
| P7 | Sesión de KPIs de noviembre con la primera lista real de licencias | Tony | Noviembre |

## 3. Datos que esperan respuesta de alguien

| # | Dato | De quién | Para qué |
|---|---|---|---|
| R1 | Tiempo de revisión de un contrato con Harvey y cuántos al mes (sin Harvey: 1 h) | Karla, vía Karime | Sustento ENN |
| R2 | ¿Harvey evitó o redujo una consulta externa (carta de intención Paydux, comparación de propuestas de despachos, liquidación Fin Útil)? | Karla, vía Karime | Valor en pesos de ENN |
| R3 | Convenios de donación: cuántos al mes y cuánto tardan | Karime (Sofía, Isis) | Segundo caso medible de ENN |
| R4 | Correo de la cotización de White & Case (carpeta FIMPE, ~$1,000,000) | Fibi o Fehebell | Fuente del dato de CN |
| R5 | Resultado concreto de cada persona de CN (tabla del 10 nov) | Belloc | Sustento CN |
| R6 | Resultado concreto de Ana Karen Martínez y compartir sus vaults de legislación con Raúl Dimas y Jesús Paúl Pallares | Gustavo Bernal | Sustento PLD; continuidad de su gerencia |
| R7 | Caso Estrella de PLD con antes y después | Gustavo Bernal | Sustento PLD |
| R8 | Tiempos reales de los KPIs 9 y 10 y antes/después de GC-01 (600 reactivos) | GC (Alejandra regresa el 24 nov) | Sustento GC |
| R9 | Metodología de KPIs 3 y 4 de CN (aprobación de Planeación y Finanzas) | Jorge Belloc | Wave |
| R10 | Confirmar por escrito si las 10 licencias de promoción siguen en 2027 | Aida (Harvey) | Renovación de marzo 2027 |

## 4. Decididas recientemente

| Fecha | Decisión | Quién | Dónde quedó |
|---|---|---|---|
| 9 nov | Inhábiles cuentan como días fuera para la excepción (3 o más días fuera con al menos 1 personal) | Tony, tras el caso de Sofía Ochoa | REGLAS_ETL 4; etl.py; test_decisiones.py |
| 9 nov | Postura ante TO: no bajar al 60%; arrancar 2027 con las 60 pagadas y no comprar las 10 promocionales si se pierden (15%) | Fibi | BITACORA 9 nov |
| 9 nov | Ante cifras distintas (66/4 de Fibi contra 67/3 del roster), prevalece lo comprobable en el export | Tony | BITACORA 9 nov |
| 9 nov | ENN: unos 400 expedientes al mes; sin Harvey 48 min por expediente y 1 h por contrato | Tony | data/sustento_casos.json |
| 9 nov | Idea "francotiradores" archivada | Tony | BITACORA |
| 3 nov | Fines de semana descartados del corte | Tony | REGLAS_ETL 4 |
| 3 nov | Formato estándar de encuesta de sesión (3 secciones, sale el martes siguiente) | Tony | HANDOFF_2026-10-20 |

## Diciembre 2026 (Tony, 27 nov)
- Agregar la nueva skill de Spaces a los reportes de Champion; código de Firma "S". Falta definir su lugar en la precedencia (W > V > Wo > O > A) antes de tocar etl.py y REGLAS_ETL.
