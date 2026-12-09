"""Confere metadados públicos do YouTube sem cookies ou autenticação."""
from datetime import datetime
import json
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from zoneinfo import ZoneInfo

import requests

ROOT = Path(__file__).resolve().parents[1]


def verificar(url):
    parsed = urlparse(url)
    if parsed.hostname == 'youtu.be':
        video_id = parsed.path.strip('/')
    elif parsed.hostname in {'www.youtube.com', 'youtube.com'}:
        video_id = parse_qs(parsed.query).get('v', [''])[0]
    else:
        raise ValueError('Use um endereço de vídeo do YouTube.')
    if not video_id or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-' for c in video_id):
        raise ValueError('ID de vídeo inválido.')
    response = requests.get('https://www.youtube.com/watch', params={'v': video_id}, timeout=30)
    response.raise_for_status()
    marker = 'ytInitialPlayerResponse = '
    index = response.text.find(marker)
    if index < 0:
        index = response.text.find('ytInitialPlayerResponse=')
    if index < 0:
        raise ValueError('Metadados do player não encontrados; não foi possível conferir o vídeo.')
    start = response.text.index('{', index)
    player, _ = json.JSONDecoder().raw_decode(response.text[start:])
    details = player.get('videoDetails', {})
    status = player.get('playabilityStatus', {})
    microformat = player.get('microformat', {}).get('playerMicroformatRenderer', {})
    if status.get('status') != 'OK' or details.get('isPrivate') is not False:
        raise ValueError('O YouTube não confirmou disponibilidade pública por link sem autenticação.')
    seconds = int(details['lengthSeconds'])
    if not 300 <= seconds <= 420:
        raise ValueError(f'Duração fora do limite de 5 a 7 minutos: {seconds}s.')
    return {
        'url': f'https://youtu.be/{video_id}', 'video_id': video_id,
        'titulo': details.get('title'), 'canal': details.get('author'),
        'duracao_segundos': seconds, 'duracao_formatada': f'{seconds // 60}min{seconds % 60:02d}s',
        'nao_listado': microformat.get('isUnlisted'), 'privado': details.get('isPrivate'),
        'player_status': status['status'], 'http_status': response.status_code,
        'acesso_sem_autenticacao_verificado': True,
        'metodo': 'GET sem cookies/login; metadados do player YouTube com status OK. Não usa navegador nem identifica participantes.',
        'verificado_em': datetime.now(ZoneInfo('America/Sao_Paulo')).isoformat(timespec='seconds'),
    }


def main():
    path = ROOT / 'docs/pitch_video/publicacao.json'
    estado = json.loads(path.read_text(encoding='utf-8'))
    evidencia = verificar(estado['url'])
    estado.update({'status': 'publicado_com_acesso_e_duracao_verificados',
        'duracao_segundos': evidencia['duracao_segundos'],
        'acesso_sem_autenticacao_verificado': True, 'verificacao_youtube': evidencia})
    path.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"Vídeo disponível sem autenticação: {evidencia['duracao_formatada']}; não listado: {evidencia['nao_listado']}.")


if __name__ == '__main__':
    main()
