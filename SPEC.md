# SPEC — Flood fill con DFS v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 2 problemas de la Familia 4
(Árboles y grafos): el flood fill y el DFS (como recorrido de
grafo). El artículo F4 (Árboles y grafos) sale el MISMO DÍA, mié
31 mar 2027 19:30, tras publicar este vídeo (19:00) y
`arbol-recorridos-altura` (30 mar).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V11). Sin
reel original: flood fill y DFS son problemas clásicos de
recursividad; no hay autor a acreditar ni enlace al original.

Repo: Gitea privado `fpena/flood-fill-dfs` + GitHub público
`reoxlab/flood-fill-dfs`, rama `dev`. **SIN CREAR todavía: los
repos se crean cuando llegue el turno de este vídeo en la cola;
cada repo nuevo necesita el sí expreso de Francisco DESPUÉS de su
aviso de control de riesgo (la aprobación general de la serie NO
sustituye esos síes por repo).**
**Publicación: miércoles 31 de marzo de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X).

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de la
corrida de Magi del 8 dic 2026 (`mediciones-recursividad-ext.py`);
el vídeo publica las de su propia corrida de verificación.

- Cuadrícula 8×10 con muro vertical de 7 celdas y un hueco en la
  fila 3: flood fill recursivo desde (0,0) pinta 73 celdas (todas
  las libres). La región se alcanza solo por el hueco.
- La columna del muro se FIJA en el repo (la corrida de
  referencia pintó 73 de 73 celdas libres = 80 − 7; el conteo no
  depende de la columna elegida, pero el repo la fija y re-mide).
- Implementar el flood fill como DFS RECURSIVO explícito (cada
  celda llama a sus 4 vecinas) para que el vídeo demuestre DFS
  de verdad, NO una cola.
- El laberinto (V9) muestra el mismo DFS sobre otra cuadrícula:
  doble cobertura honesta, no duplicado — aquí el objeto es el
  relleno, allí el camino.

## Entrega

- Vídeo: `flood-fill-dfs-9x16-v100.mp4`, **45,0 s exactos**,
  1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** la pintura ya extendiéndose celda a celda
   desde el fotograma 0, con la pregunta en grande encima
   (1 línea): «¿Un clic pinta 73 celdas?». Cero código.
2. **3–10 s — Referencia:** la cuadrícula 8×10 con el muro de 7
   celdas: la mancha avanza desde (0,0) y se señala el hueco de
   la fila 3 como la «puerta». Una cifra por plano.
3. **10–20 s — Cambio:** la mancha encuentra el hueco y pasa al
   otro lado del muro; mismo encuadre, la región se alcanza solo
   por ahí.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej. la llamada
   recursiva a las 4 vecinas `flood(x+1, y); flood(x-1, y); ...`).
   El archivo completo queda en el repo y enlazado en la
   descripción.
5. **24–36 s — Contraste:** la mancha con hueco (73 celdas)
   frente al muro sin hueco (la región queda sin pintar); misma
   escala, se señala que la puerta es el hueco.
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: un clic pinta 73 celdas, todas las
   libres; la mancha solo pasa por el hueco. Cada celda llama a
   sus 4 vecinas: eso es DFS.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- El flood fill es DFS RECURSIVO explícito, no una cola: la
  estructura del código debe demostrarlo (llamadas recursivas
  a las 4 vecinas).
- El contraste «muro sin hueco» es una variante del mismo
  código con el hueco cerrado; no es una medición independiente
  del plan (el plan solo midió el caso con hueco: 73 celdas).

## Render

- Estructura sugerida: `src/flood_fill/` con el cálculo
  (`flood.py`: DFS recursivo con contador de celdas pintadas) y
  el render (pygame 2D: la pintura se extiende celda a celda
  como una mancha + el hueco del muro como puerta; la simulación
  llena el cuadro 9:16). Música: sintetizar pista propia CC0 1.0
  o reutilizar `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026).
- Añadir/actualizar tests: flood fill desde (0,0) pinta 73
  celdas (todas las libres); sin hueco la región tras el muro
  queda sin pintar; duración 45,0 s; 1080×1920; 30 fps; pista de
  audio presente; primer fotograma con la mancha extendiéndose;
  tarjeta final solo en los últimos 3 s; sin texto «Inspirado
  en» en ningún fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, muro y hueco), t≈22 (núcleo técnico), t≈30
  (contraste con/sin hueco), t≈39 (veredicto), t≈43,5 (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 31 mar 19:00; FB/YT programar el 3 mar 19:00;
  X programar el 3 mar 19:15.
