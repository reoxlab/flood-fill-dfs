# Flood fill con DFS · v1.0.0

Se verificó en Magi, como rixuko, el HEAD de producción `b3668cb94844ec885beba8dce2d50c86695397e4` de la rama `dev`. El commit siguiente incorpora únicamente este informe. Se obtiene el HEAD de entrega con `git log -1 --format=%H -- INFORME.md` en la entrega original.

## Medición

Se ejecutó `python3 src/flood_fill/flood.py`. En la cuadrícula de 8 filas y 10 columnas se fijó el muro en la columna 4. Se numeraron ambos ejes desde cero. Con la puerta en la fila 3 se obtuvieron 7 obstáculos y 73 celdas pintadas desde (0, 0). El recorrido pasó de (3, 3) a (4, 3) y después a (5, 3).

Al cerrar la puerta se obtuvieron 8 obstáculos y 32 visitas únicas. Quedaron aisladas las 40 celdas de las columnas 5 a 9. En ambos casos se usó la misma búsqueda en profundidad (DFS), con 4 llamadas por celda recién pintada. Se compararon las coordenadas visitadas con los conjuntos de celdas alcanzables determinados por la geometría.

## Verificación

Se ejecutó `pytest -q` con resultado `7 passed`. Se verificaron los rótulos de los 1350 cuadros, el intervalo del código y el inicio del movimiento. Se comprobó el fondo del cierre en el vídeo decodificado desde el fotograma 1260 hasta el 1349, sin apariciones previas.

Se leyeron del MP4 los fotogramas de 0, 6, 22, 30, 39 y 43,5 s. Se observaron la pregunta inicial, la puerta, las llamadas recursivas, el contraste a igual escala, el veredicto y la tarjeta vino, respectivamente. La portada coincide píxel por píxel con el fotograma 900.

Se obtuvo con `ffprobe` la siguiente lectura de `video/flood-fill-dfs-9x16-v100.mp4`.

```
video  codec_name=h264  width=1080  height=1920  r_frame_rate=30/1  nb_frames=1350  duration=45.000000
audio  codec_name=aac   sample_rate=48000  nb_frames=2111  duration=45.000000
format duration=45.000000
MD5    a558ea5db962b7240b280e61b857e250
```

Se midió el AAC decodificado con `ffmpeg -i video/flood-fill-dfs-9x16-v100.mp4 -vn -af volumedetect -f null -`. Se obtuvo un volumen medio de −20,0 dB y un máximo de −6,8 dB respecto a escala completa, sin recorte. La composición sintetizada para este vídeo se ofrece bajo CC0 1.0.

## Reproducción y pendientes

Se utilizó `python3 -m src.flood_fill.render` con Pillow y NumPy del sistema, Montserrat variable en `~/.fonts/Montserrat-Variable.ttf` y FFmpeg. Se eligió Pillow para dibujar directamente los cuadros sin una ventana gráfica. Para extraer la portada se ejecutó `ffmpeg -ss 30 -i video/flood-fill-dfs-9x16-v100.mp4 -frames:v 1 video/flood-fill-dfs-portada.png`.

Los textos quedan para revisión de Francisco. El enlace de YouTube apunta a la ruta prevista en GitHub. La consulta anónima de la rama solicitó autenticación, por lo que queda pendiente validar el acceso público antes de publicar. Solo se configuró la entrega a origin/dev en Gitea.

El SPEC reserva los crons al agente principal de publicación. No se programaron las cuentas desde esta corrida de producción. Quedan pendientes Facebook y YouTube el 3 de marzo de 2027 a las 19:00 y X a las 19:15 para salida el 31 de marzo a las 19:00, junto con la publicación directa de Instagram y Threads a esa hora, en horario de Ciudad de México.
