# Progreso — Fly-in

## Contexto actual

La referencia vigente del proyecto es `flying.pdf`, versión 3.1. El archivo
`maps.tar.gz` contiene los mapas de evaluación. Su README parece anterior al
PDF 3.1 en algunos objetivos; cuando discrepen, usar el PDF 3.1 como referencia
oficial.

El proyecto está en fase de prototipo y todavía no forma un flujo ejecutable y
validado de extremo a extremo. El usuario ha eliminado `find_rutes` y `dfs` de
`set_objets.py`; `planner.py` aún conserva funciones del diseño anterior
basado en rutas completas y enumeración de planes. Revisar el estado real de
los archivos antes de continuar.

## Requisitos 3.1 que guían el trabajo

- Python 3.10+, orientación a objetos, tipado, `flake8` y `mypy`.
- No usar bibliotecas que implementen lógica de grafos.
- Las decisiones de movimiento de cada turno son simultáneas, evaluadas desde
  el estado al comienzo del turno.
- La capacidad liberada durante el turno puede reutilizarse en ese mismo turno.
  Una conexión hacia una zona restringida se libera cuando el dron llega al
  destino; otro dron puede empezar a cruzarla ese turno si respeta el resto de
  capacidades.
- El movimiento hacia una zona `restricted` cuesta dos turnos y el dron debe
  llegar en el turno siguiente, sin esperar en la conexión.
- `priority` es una preferencia de búsqueda de rutas, no una regla explícita
  que invalide un plan por dejar capacidad libre.
- Un mapa válido pero desconectado debe producir un mensaje claro de “sin
  solución”; no es un error de sintaxis del parser.
- La salida debe seguir el formato por turno del PDF y la visualización debe
  proporcionar feedback visual.
- El requisito de rendimiento es quedar dentro del 25 % del óptimo en cada
  uno de los nueve mapas easy/medium/hard. Llegar al óptimo exacto es bonus.
  El Challenger es opcional y queda fuera del objetivo actual.

## Mapas del paquete

Las rutas de esta tabla son caminos simples del grafo (sin repetir zonas),
contadas a partir de los archivos del tar. No son planes de drones ni
consideran todavía las capacidades temporales. Los mapas incluidos no declaran
zonas `blocked`; aun así, el parser y el buscador deben admitirlas.

| Nivel | Mapa | Drones | Zonas | Conexiones | Rutas simples |
|---|---|---:|---:|---:|---:|
| Easy | Linear path | 2 | 4 | 3 | 1 |
| Easy | Simple fork | 4 | 5 | 5 | 2 |
| Easy | Basic capacity | 4 | 4 | 3 | 1 |
| Medium | Dead end trap | 5 | 6 | 5 | 1 |
| Medium | Circular loop | 6 | 7 | 7 | 2 |
| Medium | Priority puzzle | 5 | 7 | 7 | 2 |
| Hard | Maze nightmare | 8 | 17 | 22 | 33 |
| Hard | Capacity hell | 12 | 15 | 21 | 44 |
| Hard | Ultimate challenge | 15 | 31 | 37 | 60 |

Óptimos publicados en el PDF 3.1, en el mismo orden por nivel:

- Easy: 4, 4 y 4 turnos.
- Medium: 8, 10 y 6 turnos.
- Hard: 13, 16 y 26 turnos.

La enumeración de todas las rutas es manejable en estos mapas, pero enumerar
todas las distribuciones de drones entre las rutas no lo es en hard: incluso
contando solo cantidades por ruta, serían aproximadamente 77 millones,
439 mil millones y 1,8 × 10^15 distribuciones para los tres mapas hard. Evitar
la búsqueda exhaustiva de todos los planes.

## Decisiones de diseño vigentes

- Mantener el modelo `Park`, `Street`, `Map`, `Drone` y `Plan` solo cuando
  cada clase tenga una responsabilidad útil en el diseño secuencial. La nueva
  clase `Pathfinding` sustituye la responsabilidad anterior de `Rute`; revisar
  si `Plan` sigue siendo necesario cuando el itinerario temporal esté definido.
- Sustituir la enumeración DFS de todas las rutas y todas las distribuciones
  por búsqueda de camino para un dron, reserva temporal de recursos y
  planificación secuencial del siguiente dron.
- Las reservas de zonas y conexiones deben estar indexadas por turno; no
  reducir permanentemente la capacidad del objeto `Park` o `Street`.
- `Park.capacity` y `Street.capacity` son límites fijos. La ocupación y las
  reservas se consultan por turno, porque un único contador `occupied` no
  representa la disponibilidad futura.
- En un movimiento normal, la conexión se usa durante ese turno y el destino
  ocupa capacidad de parque al llegar. Hacia una zona `restricted`, el dron
  permanece en tránsito por la conexión y debe llegar en el turno siguiente;
  la conexión se libera al llegar y puede reutilizarse durante ese mismo turno.
- Evaluar los movimientos de cada turno simultáneamente: contar las salidas
  que liberan capacidad y las entradas/llegadas que la consumen, sin que la
  disponibilidad dependa del orden de iteración de los drones.
- Planificar cada dron con una búsqueda Dijkstra adaptada a duración de
  movimientos, disponibilidad temporal y preferencia `priority`. La simulación
  final debe respetar decisiones simultáneas, capacidad liberada en el turno y
  tránsito restringido.
- No generar ni almacenar todas las distribuciones posibles de planes. La
  planificación secuencial es la estrategia elegida para los nueve mapas
  obligatorios; debe medirse contra los límites del 25 %.
- Mantener el objetivo de aprendizaje: explicar y validar cada pieza antes de
  avanzar, sin reemplazar el código del usuario sin petición explícita.

## Siguiente hoja de ruta

1. **Estabilizar modelo y flujo de construcción**
   - Corregir constructores para que guarden los valores recibidos.
   - Confirmar que `Park`, `Street` y `Map` quedan relacionados correctamente.
   - Separar error de parsing de mapa válido pero sin solución.
2. **Retirar el generador exhaustivo anterior**
   - En `planner.py`, retirar `correct_steps`, `plan_generator` y la
     `simualtion(plan)` antigua una vez confirmada su sustitución.
   - Decidir si `Rute` y `Plan` se eliminan o si se reutilizan para guardar el
     itinerario temporal de cada dron.
3. **Diseñar disponibilidad y reservas temporales**
   - Mantener `Park.capacity` y `Street.capacity` como capacidades base
     inmutables y consultar reservas/ocupación por turno.
   - En cada turno, calcular conjuntamente las plazas liberadas por salidas y
     las consumidas por entradas y llegadas.
   - Un movimiento normal reserva la conexión durante el turno de cruce; un
     tránsito hacia `restricted` mantiene ocupada la conexión hasta la llegada
     obligatoria del turno siguiente, cuando se libera y puede reutilizarse.
4. **Implementar Dijkstra adaptado**
   - Primero estabilizar y comprobar la versión simple de Dijkstra y la
     reconstrucción del camino.
   - Ampliar el estado de búsqueda para distinguir el parque y el turno de
     llegada; añadir la opción de esperar un turno cuando sea legal.
   - Comparar alternativas por tiempo de llegada teniendo en cuenta la
     disponibilidad por turno de parques y conexiones.
   - Usar costes de entrada: normal/priority = 1 y restricted = 2; preferir
     `priority` como criterio de desempate, sin cambiar los costes reales.
   - Representar el tránsito `restricted` de forma que el dron llegue en el
     siguiente turno y no pueda esperar en la conexión.
5. **Planificar drones secuencialmente**
   - Para cada dron, buscar camino a partir de su turno de salida.
   - Si no hay camino temporalmente disponible, avanzar el turno de salida y
     reintentar.
   - Al encontrarlo, reservar los recursos de ese itinerario antes de planificar
     el siguiente dron.
6. **Ejecutar la programación por turnos**
   - Aplicar los itinerarios reservados de forma simultánea.
   - Respetar capacidad de zonas/conexiones y capacidad liberada durante el
     mismo turno.
   - Forzar la llegada al turno siguiente tras el tránsito restricted.
   - Generar la salida exigida turno a turno.
7. **Probar corrección y rendimiento**
   - Empezar por mapas easy, continuar con medium y hard.
   - Comprobar legalidad de movimientos y comparar turnos con el óptimo 3.1.
   - Cumplir el máximo del 25 % en los nueve mapas y medir tiempo de cómputo.
8. **Completar entrega**
   - Formato de salida, visualización, Makefile, README en inglés, pruebas,
     `flake8` y `mypy`.

## Pendiente de confirmar con compañeros

Confirmar cómo interpretan en evaluación la preferencia `priority`. El texto
3.1 dice que debe priorizarse en los algoritmos de búsqueda de rutas; no dice
que haya que llenar su capacidad antes de enviar drones por otras rutas.
Mientras no haya una aclaración distinta, implementar la prioridad como
preferencia de búsqueda, no como condición de validez del plan.
