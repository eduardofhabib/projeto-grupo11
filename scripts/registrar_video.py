"""Registra o vídeo REAL já publicado, após a conferência manual de participação e acesso."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlparse

import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--url',required=True,help='YouTube não listado ou Google Drive público por link.')
    p.add_argument('--arquivo',type=Path,required=True,help='MP4/WebM da gravação real, para conferir duração.')
    p.add_argument('--eduardo-fala-e-aparece',action='store_true')
    p.add_argument('--nicolas-fala-e-aparece',action='store_true')
    p.add_argument('--acesso-anonimo-verificado',action='store_true',help='Use após abrir o link em janela anônima sem login.')
    a=p.parse_args()
    if not all([a.eduardo_fala_e_aparece,a.nicolas_fala_e_aparece,a.acesso_anonimo_verificado]):
        p.error('Confira fala e câmera dos dois e abra o link em janela anônima; só então marque as três confirmações.')
    url=urlparse(a.url)
    if url.scheme!='https' or url.hostname not in {'youtube.com','www.youtube.com','youtu.be','drive.google.com'}:
        p.error('Use um link HTTPS do YouTube ou Google Drive.')
    if not a.arquivo.is_file(): p.error('Arquivo de vídeo não encontrado.')
    digest=hashlib.sha256(a.arquivo.read_bytes()).hexdigest()
    base=json.loads((ROOT/'docs/pitch_video/video_base.json').read_text(encoding='utf-8'))
    if digest==base['sha256']: p.error('O vídeo-base não tem as falas reais dos integrantes e não é o pitch final.')
    probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(a.arquivo)],capture_output=True,text=True,encoding='utf-8',errors='replace')
    match=re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)',probe.stderr)
    if not match:p.error('Não foi possível ler a duração do vídeo.')
    horas,minutos,segundos=map(float,match.groups()); duracao=horas*3600+minutos*60+segundos
    if not 300<=duracao<=420:p.error(f'Vídeo deve ter entre 5 e 7 minutos; encontrado {duracao:.1f}s.')
    if 'Audio:' not in probe.stderr:p.error('Vídeo não tem faixa de áudio.')
    estado={'status':'registrado_com_conferencia_manual','url':a.url,'duracao_segundos':duracao,
        'eduardo_fala_e_aparece':True,'nicolas_fala_e_aparece':True,
        'acesso_anonimo_verificado':True,'metodo_confirmacao':'declaração manual após assistir e abrir o link sem login',
        'sha256_video_real':digest}
    readme=ROOT/'README.md'; texto=readme.read_text(encoding='utf-8')
    bloco=f'<!-- VIDEO_FINAL_INICIO -->\n**Vídeo final do pitch:** [assistir à gravação de Eduardo e Nícolas]({a.url}).\n<!-- VIDEO_FINAL_FIM -->'
    texto,n=re.subn(r'<!-- VIDEO_FINAL_INICIO -->.*?<!-- VIDEO_FINAL_FIM -->',lambda m:bloco,texto,flags=re.S)
    if n!=1:p.error('Marcador do vídeo não encontrado uma única vez no README.')
    texto=texto.replace('**O vídeo real com fala e câmera dos dois integrantes ainda precisa ser gravado, publicado e testado sem login.**',
        '**Vídeo real registrado abaixo, com duração e participação conferidas manualmente pelos integrantes.**')
    texto=texto.replace('- [ ] Gravar as falas reais, com Eduardo e Nícolas falando e aparecendo em câmera.',
        '- [x] Gravar as falas reais, com Eduardo e Nícolas falando e aparecendo em câmera.')
    texto=texto.replace('- [ ] Publicar o vídeo, testar seu link anônimo e registrá-lo no README e texto do AVA.',
        '- [x] Publicar o vídeo, testar seu link anônimo e registrá-lo no README e texto do AVA.')
    (ROOT/'docs/pitch_video/publicacao.json').write_text(json.dumps(estado,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    readme.write_text(texto,encoding='utf-8')
    (ROOT/'docs/texto_para_ava.txt').write_text(
        'Grupo 11 — Entrega final de Data Science\nEduardo Fernandes Habib Vieira — RA 2310935\n'
        'Nícolas Amaral de Almeida — RA 2310794\n\nRepositório: https://github.com/eduardofhabib/projeto-grupo11\n'
        f'Vídeo do pitch: {a.url}\n',encoding='utf-8')
    print('Link real registrado no README e no texto do AVA. Revise e publique as alterações no GitHub.')


if __name__=='__main__':
    main()
