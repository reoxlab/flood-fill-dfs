"""Genera el máster desde la raíz con python3 -m src.flood_fill.render."""
import inspect
import math
import subprocess
import tempfile
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .flood import recorrido, MURO, PUERTA

G, W, V, B = '#CCA757', '#FFF5DE', '#80001E', '#131315'
CASOS = [recorrido(False), recorrido(True)]
N = len(CASOS[1][1])
CODIGO = inspect.getsource(recorrido).split('visitas[x, y] = len(visitas)')[1].strip().splitlines()[:4]
BASE = Path('video/flood-fill-dfs')
LOGO = Image.open('assets/logo-v2.png').convert('RGBA')


@lru_cache(None)
def fuente(tam, peso):
    """Devuelve Montserrat para el tamaño en píxeles y el peso variable solicitados."""
    f = ImageFont.truetype(str(Path.home()/'.fonts/Montserrat-Variable.ttf'), tam)
    f.set_variation_by_axes([peso])
    return f


def rotulo(d, y, s, tam=48, color=W, peso=700, x=510, ancho=890):
    """Centra el texto s en (x,y) sobre d con tamaño, color y peso dados. Valida el ancho y no devuelve valor."""
    f = fuente(tam, peso)
    while d.textlength(s, font=f) > ancho:
        tam -= 1
        f = fuente(tam, peso)
    d.text((x, y), s, font=f, fill=color, anchor='mm')


@lru_cache(None)
def fondo(fin):
    """Devuelve el fondo con marca para el cierre si fin es verdadero o para la simulación."""
    im = Image.new('RGB', (1080, 1920), V if fin else B)
    d = ImageDraw.Draw(im)
    lado = 310 if fin else 112
    logo = LOGO.resize((lado, lado), Image.Resampling.LANCZOS)
    im.paste(logo, (385, 423) if fin else (303, 12), logo)
    if fin:
        rotulo(d, 869, '¡Suscríbete!', 100, G, 800, 540)
        rotulo(d, 1010, 'Ciencia y tecnología sin humo', 51, 'white', 600, 540)
        rotulo(d, 1215, '@reoxlab', 66, G, 750, 540)
    else:
        rotulo(d, 68, 'REOX LAB', 53, G, 800, 586)
        d.rounded_rectangle((300, 132, 720, 200), 34, V)
        rotulo(d, 165, 'Simulado con Python', 34)
        for y in range(255, 1650, 34):
            for x in range(34, 1080, 34):
                d.ellipse((x,y,x+2,y+2), '#30282B')
    return im


def panel(d, y, paso, abierto, progreso, t):
    """Dibuja sin retorno la cuadrícula desde y con paso en píxeles. El estado, las visitas fraccionarias y los segundos controlan la puerta y el frente."""
    muro, orden = CASOS[abierto]
    izq = 510 - 5*paso
    d.rounded_rectangle((izq-12,y-12,izq+10*paso+12,y+8*paso+12),22,'#201C20', '#594A37', 2)
    for j in range(8):
        for i in range(10):
            a,b = izq+i*paso+4,y+j*paso+4
            caja = a,b,a+paso-8,b+paso-8
            bloque = (i,j) in muro
            d.rounded_rectangle(caja, 10, V if bloque else '#303036', '#C3475B' if bloque else '#424248', 2)
            if bloque:
                for k in range(3):
                    u = a+paso//2-22+k*11
                    d.line((u,b+paso//2+5,u+12,b+paso//2-13),'#DF7783',3)
    for k,(i,j) in enumerate(orden):
        p = min(1, progreso-k)
        if p <= 0:
            break
        x,z = izq+(i+.5)*paso,y+(j+.5)*paso
        r = (paso/2-4)*math.sqrt(p)
        d.rounded_rectangle((x-r,z-r,x+r,z+r), min(10,r), G if progreso-k>=2 else '#FFDE89')
        if k==0:
            d.ellipse((x-12,z-12,x+12,z+12),V)
        if 0 < progreso-k <= 1 and k:
            d.ellipse((x-7,z-7,x+7,z+7),B)
    a,b = izq+MURO*paso,y+PUERTA*paso
    d.rounded_rectangle((a,b,a+paso,b+paso),13,outline=W,width=4+round(2*math.sin(5*t)))


def cuadro(n):
    """Devuelve la imagen RGB del fotograma n a 30 fps. Los dos ensayos se sincronizan por visita."""
    t = n/30
    im = fondo(t>=42).copy()
    if t>=42:
        return im
    d = ImageDraw.Draw(im)
    if 24<=t<36:
        for abierto,y in [(True,364),(False,1042)]:
            rotulo(d,y-65,'Con hueco' if abierto else 'Sin hueco',54,G if abierto else W)
            panel(d,y,65,abierto,min(N+2, 12+(t-24)*11),t)
        return im
    titulo, pie, detalle = (
        (f'¿Un clic pinta {N} celdas?', 'Relleno por inundación', 'Se empieza en la esquina superior izquierda.') if t<3 else
        ('Cuadrícula de 8 × 10', 'El muro separa la cuadrícula.', 'El borde blanco señala la puerta.') if t<6 else
        ('Un muro de 7 celdas', '¿Por dónde pasa la pintura?', 'Solo se avanza entre celdas que comparten lado.') if t<8 else
        ('La puerta está en la fila 3', 'Se cuenta desde cero.', 'El hueco conecta ambos lados del muro.') if t<10 else
        ('La pintura cruza el muro', 'Solo se pasa por el hueco.', 'Cada celda se pinta una sola vez.') if t<15 else
        ('Búsqueda en profundidad', 'Se sigue una rama hasta el final.', 'Al regresar, se explora la siguiente.') if t<20 else
        ('Llamadas recursivas', '', '') if t<24 else
        (f'Sí, se pintan {N} celdas.', 'Todas las celdas libres.', 'Solo se llega al otro lado por el hueco.') if t<39 else
        ('Cada celda llama a 4 vecinas', 'Búsqueda en profundidad (DFS)', 'Se marca la celda antes de continuar.'))
    rotulo(d,345,titulo,60 if len(titulo)>23 else 68)
    p = float(np.interp(t,[0,3,10,11,20,24,36,42],[1.25,6,13,15,57,N+2,N+2,N+2]))
    panel(d,510,86,True,p,t)
    if 20<=t<24:
        d.rounded_rectangle((80,1230,940,1584),30,'#30181F',G,3)
        for k,linea in enumerate(CODIGO):
            rotulo(d,1280+82*k,linea.strip(),55,G,650)
    else:
        rotulo(d,1330,pie,47,G)
        rotulo(d,1430,detalle,35,W,500)
        d.rounded_rectangle((80,1530,940,1538),4,'#423638')
        d.rounded_rectangle((80,1530,80+860*p/(N+2),1538),4,G)
    return im


def musica(path):
    """Escribe en path una composición original CC0 1.0 sin retorno. Se normaliza la señal RMS antes de cuantizar a 16 bits."""
    sr = 48000
    mix = np.zeros(sr*45)
    rng = np.random.default_rng(31)
    for k in range(144):
        inicio = k*15000
        t = np.arange(min(sr*2,len(mix)-inicio))/sr
        acorde = [(50,57,60,65,69),(46,53,57,62,65),(41,48,55,60,64),(48,55,58,62,67)][k//8%4]
        nota = acorde[[1,3,4,2,3,1,4,3][k%8]] + (12 if k%16 in (6,11) else 0)
        fase = 2*np.pi*440*2**((nota-69)/12)*t
        pulso = (1-np.exp(-150*t))*np.exp(-4*t)
        voz = pulso*(np.sin(fase)+.22*np.sin(2.003*fase)+.08*np.sin(3*fase))
        if k%4==0:
            bajo = 2*np.pi*440*2**((acorde[0]-81)/12)*t
            voz += 1.25*np.sin(bajo)*(1-np.exp(-45*t))*np.exp(-2*t)
            voz += .8*np.sin(310*t+11*(1-np.exp(-40*t)))*np.exp(-16*t)
        if k%2 and k>12:
            voz += .12*rng.normal(size=len(t))*np.exp(-65*t)
        mix[inicio:inicio+len(t)] += voz
    mix[-sr:] *= np.linspace(1,0,sr)
    mix *= .1/np.sqrt(np.mean(mix**2))
    assert abs(mix).max()<1
    with wave.open(path,'wb') as f:
        f.setparams((1,2,sr,0,'NONE','NONE'))
        f.writeframes((mix*32767).astype('<i2').tobytes())


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        audio = tmp+'/musica.wav'
        musica(audio)
        with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
                '-s','1080x1920','-r','30','-i','-','-i',audio,'-c:v','libx264','-preset','veryfast',
                '-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',
                str(BASE)+'-9x16-v100.mp4'],stdin=subprocess.PIPE) as proc:
            for frame in range(1350):
                proc.stdin.write(cuadro(frame).tobytes())
            proc.stdin.close()
            assert proc.wait()==0
