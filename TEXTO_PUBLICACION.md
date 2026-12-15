# Piensa recursivo · Relleno por inundación

## Instagram

¿Un clic pinta 73 celdas? En esta cuadrícula de 8 × 10 se empieza en la esquina superior izquierda. Se pinta una celda y se repite la operación con las que comparten un lado.

El muro tiene un hueco. Al cerrarlo, solo se pintan 32 celdas. ¿Qué pasaría si se hiciera clic del otro lado?

Simulación en Python. Música propia CC0 1.0.
#python #ReoxLab #recursividad #grafos

## Threads

Al cerrar una sola celda, el relleno pasa de 73 a 32 celdas. Se conserva el punto de partida y se usa la misma búsqueda en profundidad. ¿Cuántas se pintarían si se empezara a la derecha del muro cerrado?

Simulación en Python. Música propia CC0 1.0.
#python #ReoxLab

## Facebook

¿Por qué se quedan 40 celdas libres sin pintar al cerrar un solo hueco?

En una cuadrícula de 8 × 10 se colocó un muro de 7 celdas. Desde la esquina superior izquierda se alcanzaron las 73 celdas libres. Al cerrar la puerta se pintaron las 32 de la izquierda, mientras que las 40 de la derecha quedaron aisladas.

En la búsqueda en profundidad (DFS) se marca cada celda antes de llamar de nuevo a la función. Si se regresa a una celda ya pintada, la llamada termina. Así se evita recorrer un ciclo indefinidamente.

Simulación en Python. Música propia CC0 1.0.
#python #ReoxLab #grafos #recursividad

## YouTube

### Título

¿Un clic pinta 73 celdas? Relleno por inundación en Python

### Descripción

Se parte de la esquina superior izquierda de una cuadrícula de 8 × 10. Con el hueco abierto se pintan las 73 celdas libres. Al cerrarlo, se pintan 32.

Se implementó el relleno por inundación (flood fill) mediante una búsqueda en profundidad (DFS). Cada llamada válida marca una celda y explora las posiciones contiguas, sin avanzar en diagonal.

Código en Python
https://github.com/reoxlab/flood-fill-dfs/blob/dev/src/flood_fill/flood.py

Música propia CC0 1.0.
#python #ReoxLab #recursividad #grafos

## X

¿Un clic pinta 73 celdas? Al cerrar el único hueco del muro se pintan 32 desde la misma esquina. Se usó una búsqueda en profundidad (DFS) en Python. ¿Qué cambia si se empieza del otro lado?

Música propia CC0 1.0.
#python #ReoxLab
