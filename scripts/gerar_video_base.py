"""Gera vídeo-base sem narração (6min10s), com os slides e as indicações de fala."""
import hashlib
import json
from pathlib import Path
import subprocess

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager

ROOT=Path(__file__).resolve().parents[1]
VIDEO=ROOT/'docs/pitch_video'
TRABALHO=VIDEO/'trabalho'


def main():
    TRABALHO.mkdir(exist_ok=True)
    r=json.loads((VIDEO/'roteiro.json').read_text(encoding='utf-8'))
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    fontpath=font_manager.findfont('DejaVu Sans')
    fonte=ImageFont.truetype(fontpath,24)
    segmentos=[]
    for s in r['blocos']:
        frame=Image.new('RGB',(1920,1080),'#153049')
        with Image.open(VIDEO/f'slide_{s["slide"]:02d}.png') as img:
            img=img.convert('RGB').resize((1800,1012),Image.Resampling.LANCZOS)
            frame.paste(img,(60,0))
        d=ImageDraw.Draw(frame)
        inicio,fim=s['inicio_segundos'],s['fim_segundos']
        cue=(f'VÍDEO-BASE SEM NARRAÇÃO  |  {inicio//60:02d}:{inicio%60:02d}–{fim//60:02d}:{fim%60:02d}'
             f'  |  Fala: {s["integrante"]}  |  Grave com câmera e microfone')
        d.text((60,1031),cue,font=fonte,fill='white')
        png=TRABALHO/f'base_{s["slide"]:02d}.png'
        frame.save(png)
        segmento=TRABALHO/f'parte_{s["slide"]:02d}.mp4'
        subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-loop','1','-framerate','1',
            '-i',str(png),'-t',str(s['duracao_planejada_segundos']),'-vf','fps=24',
            '-c:v','libx264','-tune','stillimage','-preset','veryfast','-crf','22','-pix_fmt','yuv420p',
            '-an',str(segmento)],check=True)
        segmentos.append(segmento)
        print(f'Slide {s["slide"]}/8 renderizado.',flush=True)
    lista=TRABALHO/'concat.txt'
    lista.write_text(''.join(f"file '{p.as_posix()}'\n" for p in segmentos),encoding='utf-8')
    destino=VIDEO/'video_base_sem_narracao.mp4'
    subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0',
        '-i',str(lista),'-c','copy','-movflags','+faststart',str(destino)],check=True)
    dados={'tipo':'video_base_sem_narracao','substitui_gravacao_real':False,
        'duracao_planejada_segundos':r['duracao_planejada_segundos'],'resolucao':[1920,1080],
        'fps':24,'arquivo':destino.relative_to(ROOT).as_posix(),
        'sha256':hashlib.sha256(destino.read_bytes()).hexdigest(),'tamanho_bytes':destino.stat().st_size,
        'participacao_real_dos_integrantes':False,'audio':False}
    (VIDEO/'video_base.json').write_text(json.dumps(dados,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Vídeo-base pronto: 6min10s, 1080p, sem narração. Grave as falas reais antes de entregar.')


if __name__=='__main__':
    main()
