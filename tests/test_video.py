"""Pruebas de la simulación y de los archivos entregados."""
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image
from src.flood_fill import render
from src.flood_fill.flood import recorrido

VIDEO = str(render.BASE)+'-9x16-v100.mp4'


def test_abierto():
    """Sin parámetros ni retorno, contrasta la ruta con el conjunto geométrico de celdas libres."""
    muro, ruta = recorrido()
    assert muro == {(4,y) for y in range(8) if y!=3}
    assert len(ruta) == len(set(ruta)) == 73
    assert set(ruta) == {(x,y) for x in range(10) for y in range(8)} - muro
    assert ruta[0] == (0,0) and ruta[12:15] == [(3,3),(4,3),(5,3)]


def test_cerrado():
    """Sin parámetros ni retorno, verifica que la pared completa aísle el lado derecho."""
    muro, ruta = recorrido(False)
    assert len(muro)==8 and len(ruta)==32
    assert set(ruta)=={(x,y) for x in range(4) for y in range(8)}


def test_formato():
    """Sin parámetros ni retorno, lee ambos flujos y comprueba las duraciones en segundos."""
    v,a = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',VIDEO]))['streams']
    assert (v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==('h264',1080,1920,'30/1','1350')
    assert a['codec_name']=='aac' and float(v['duration'])==float(a['duration'])==45


def test_planos():
    """Sin parámetros ni retorno, revisa movimiento inicial y fondo de cierre en cada cuadro decodificado."""
    datos = subprocess.check_output(['ffmpeg','-loglevel','error','-i',VIDEO,'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-'])
    frames = np.frombuffer(datos,np.uint8).reshape(1350,192,108,3)
    assert frames[0,53,11,0]>175
    assert (frames[10,51:60,17:25,0]>160).sum() > (frames[0,51:60,17:25,0]>160).sum()>0
    assert np.array_equal(frames[:,180,10,0]>90, np.arange(1350)>=1260)


def test_portada():
    """Sin parámetros ni retorno, compara los píxeles de la portada con el cuadro 900 del máster."""
    datos = subprocess.check_output(['ffmpeg','-loglevel','error','-ss','30','-i',VIDEO,'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-'])
    assert Image.open(str(render.BASE)+'-portada.png').tobytes()==datos


def test_rotulos(monkeypatch):
    """Con monkeypatch de pytest registra todos los rótulos sin rasterizar la cuadrícula. No devuelve valor."""
    textos = []
    def registrar(d,y,s,*args,**kwargs):
        """Guarda s e ignora el lienzo d, ordenada y y opciones tipográficas. No devuelve valor."""
        textos.append(s)
    def omitir(*args):
        """Omite el dibujo de celdas para cualquier conjunto de argumentos, sin devolver valor."""
    render.fondo.cache_clear()
    monkeypatch.setattr(render,'rotulo',registrar)
    monkeypatch.setattr(render,'panel',omitir)
    for n in range(1350):
        textos.clear()
        render.cuadro(n)
        assert not any('inspirado en' in s.lower() for s in textos)
        assert ('flood(x + 1, y)' in textos)==(600<=n<720)
        if n==0:
            assert '¿Un clic pinta 73 celdas?' in textos
        if n==1260:
            assert '¡Suscríbete!' in textos
    render.fondo.cache_clear()


def test_publicacion():
    """Sin parámetros ni retorno, verifica los límites de caracteres y los resultados divulgados."""
    texto = Path('TEXTO_PUBLICACION.md').read_text()
    assert len(texto.split('## X\n')[-1].strip())<=280
    assert len(texto.split('## Threads\n')[1].split('##')[0].strip())<=500
    assert '#cfd' not in texto.lower() and texto.count('73')>=5
