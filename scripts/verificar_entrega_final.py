"""Confere a entrega técnica; --exigir-entrega-completa exige também vídeo real e contribuições."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3
import subprocess

import imageio_ffmpeg
import nbformat
import pandas as pd
from PIL import Image
from pypdf import PdfReader

from verificar_cp2 import exigir, main as verificar_sql, sha256

ROOT=Path(__file__).resolve().parents[1]
EDA=ROOT/'dados/tratados/eda'
VIDEO=ROOT/'docs/pitch_video'


def audit_contribuicoes():
    commits=subprocess.check_output(['git','log','--format=%H|%an'],cwd=ROOT,text=True,encoding='utf-8').splitlines()
    resultado={'Eduardo':{'commits':0,'commits_com_alteracoes':0},'Nícolas':{'commits':0,'commits_com_alteracoes':0}}
    for registro in commits:
        commit,autor=registro.split('|',1)
        pessoa='Eduardo' if 'eduardo' in autor.lower() else 'Nícolas' if 'nicolas' in autor.lower() or 'nícolas' in autor.lower() else None
        if pessoa:
            resultado[pessoa]['commits']+=1
            diff=subprocess.check_output(['git','diff-tree','--root','--no-commit-id','--name-only','-r',commit],cwd=ROOT,text=True,encoding='utf-8')
            resultado[pessoa]['commits_com_alteracoes']+=int(bool(diff.strip()))
    return resultado


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--exigir-entrega-completa',action='store_true')
    args=parser.parse_args()
    verificar_sql()
    resumo=json.loads((EDA/'resumo_final_eda.json').read_text(encoding='utf-8'))
    exigir(resumo['versao']=='final','EDA ainda está marcada como parcial.')
    exigir(resumo['sha256_banco']==sha256(ROOT/'dados/projeto.db'),'Banco foi alterado após a EDA.')
    notebooks={}
    for p in sorted((ROOT/'notebooks').glob('0[123]_*.ipynb')):
        n=nbformat.read(p,as_version=4);nbformat.validate(n)
        codigos=[c for c in n.cells if c.cell_type=='code' and c.source.strip()]
        exigir([c.execution_count for c in codigos]==list(range(1,len(codigos)+1)),f'Execute {p.name} inteiro em kernel novo.')
        exigir(not any(o.output_type=='error' for c in codigos for o in c.outputs),f'Erro salvo em {p.name}.')
        notebooks[p.name]={'celulas_executadas':len(codigos),'erros':0}
        if p.name.startswith('03_'):
            primeiro=next(i for i,c in enumerate(n.cells) if c.cell_type=='code')
            texto='\n'.join(c.source for c in n.cells[:primeiro])
            exigir(all(f'| H{i} |' in texto for i in range(1,6)),'Hipóteses precisam preceder os resultados.')
            exigir('Público-alvo' in texto and 'Big Idea' in texto,'Falta público e Big Idea em texto.')
    exigir(len(notebooks)==3,'São necessários três notebooks.')
    tipos=resumo['tipos_graficos_individuais']
    exigir(len(tipos)>=6 and len(set(tipos.values()))>=4,'Exigidos seis gráficos de quatro tipos.')
    exigir({'histograma','linha','barras','dispersão'}<=set(tipos.values()),'Falta distribuição, comparação, tempo ou relação.')
    arquivos=[]
    for f in resumo['figuras']:
        p=ROOT/'figuras'/f['arquivo']
        with Image.open(p) as img:
            exigir(img.format=='PNG' and min(img.size)>=600,f'PNG inválido: {p.name}');img.verify()
        exigir(f['fonte'].startswith('Fonte:'),f'Fonte ausente: {p.name}')
        exigir(all(a['x'] and a['y'] and '(' in a['x'] and '(' in a['y'] for a in f['eixos']),f'Eixos/unidades ausentes: {p.name}')
        arquivos.append(p)
    painel=next(f for f in resumo['figuras'] if f['arquivo']==resumo['painel_final'])
    exigir(len(painel['eixos'])>=3,'Painel final sem três gráficos.')
    exigir(any(f['arquivo']==resumo['antes_depois'] and len(f['eixos'])==2 for f in resumo['figuras']),'Falta antes/depois.')
    exigir(len(resumo['hipoteses'])==5 and all(h['status_provisorio'] in {'confirmada','refutada','inconclusiva'} for h in resumo['hipoteses']),'Hipóteses sem conclusão.')
    # Compara a análise nova com uma nova agregação de dados diretamente da VIEW.
    with closing(sqlite3.connect((ROOT/'dados/projeto.db').as_uri()+'?mode=ro',uri=True)) as con:
        origem=pd.read_sql_query("SELECT anos_codigo_limpo,salario_anual_usd_limpo FROM vw_survey_integrado WHERE country_code='BRA' AND survey_year=2025",con)
    origem['experiencia_grupo']=pd.cut(origem.anos_codigo_limpo,[-.01,5,10,20,50],labels=['Até 5 anos','>5 a 10 anos','>10 a 20 anos','>20 a 50 anos'])
    atual=origem.groupby('experiencia_grupo',observed=True).salario_anual_usd_limpo.agg(n='count',mediana='median').reset_index()
    esperado=pd.read_csv(EDA/'experiencia_brasil_2025.csv')
    atual['experiencia_grupo']=atual.experiencia_grupo.astype(str)
    pd.testing.assert_frame_equal(atual,esperado,check_dtype=False)
    executivo=ROOT/'docs/resumo_executivo.pdf'; r=PdfReader(executivo)
    exigir(len(r.pages)==1,'Resumo executivo deve ter uma página.')
    exigir(2<=len(r.pages[0].images)<=3,'Resumo deve conter dois ou três gráficos.')
    txt=r.pages[0].extract_text()
    exigir(all(k in txt.lower() for k in ['40,0%','limites','fonte','negoci','carreira']),'Resumo sem achado, recomendação ou limite.')
    slides=ROOT/'docs/pitch_slides.pdf'; prs=PdfReader(slides)
    exigir(1<=len(prs.pages)<=10,'Pitch deve ter até dez slides.')
    exigir(len(prs.pages)==8,'Roteiro e slides esperam oito blocos.')
    exigir(all(len(p.images)<=1 for p in prs.pages),'Use no máximo um gráfico por slide.')
    roteiro=json.loads((VIDEO/'roteiro.json').read_text(encoding='utf-8'))
    exigir(300<=sum(s['duracao_planejada_segundos'] for s in roteiro['blocos'])<=420,'Roteiro fora de 5 a 7 minutos.')
    exigir({s['integrante'] for s in roteiro['blocos']}=={'Eduardo','Nícolas'},'Falta fala de um dos integrantes.')
    base=json.loads((VIDEO/'video_base.json').read_text(encoding='utf-8'))
    filme=ROOT/base['arquivo']
    exigir(sha256(filme)==base['sha256'],'Vídeo-base difere do registro.')
    probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(filme)],capture_output=True,text=True,encoding='utf-8',errors='replace')
    match=re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)',probe.stderr)
    exigir(match is not None,'Vídeo-base ilegível.')
    hh,mm,ss=map(float,match.groups()); duracao=hh*3600+mm*60+ss
    exigir(abs(duracao-roteiro['duracao_planejada_segundos'])<.1,'Duração do vídeo-base divergente.')
    exigir('1920x1080' in probe.stderr and 'Audio:' not in probe.stderr,'Vídeo-base deve ser 1080p e sem narração.')
    for nome in ['dicionario_dados.md','fluxo_etl.md','diagrama_fluxo.pdf','diagrama_fluxo.png','roteiro_pitch.md','roteiro_pitch.pdf','pitch_slides.pptx']:
        exigir((ROOT/'docs'/nome).is_file(),f'Arquivo ausente: {nome}')
    estado=json.loads((VIDEO/'publicacao.json').read_text(encoding='utf-8'))
    video_ok=(estado.get('status') in {'registrado_com_conferencia_manual','publicado_com_acesso_e_duracao_verificados'}
        and bool(estado.get('url'))
        and all(estado.get(k) for k in ['eduardo_fala_e_aparece','nicolas_fala_e_aparece'])
        and (estado.get('acesso_anonimo_verificado') or estado.get('acesso_sem_autenticacao_verificado'))
        and 300 <= (estado.get('duracao_segundos') or 0) <= 420)
    exigir(estado['url'] in (ROOT/'README.md').read_text(encoding='utf-8'),'Link do vídeo ausente no README.')
    exigir(estado['url'] in (ROOT/'docs/texto_para_ava.txt').read_text(encoding='utf-8'),'Link do vídeo ausente no texto do AVA.')
    entrega=ROOT/'docs/entrega_final_ava.pdf'
    pdf_entrega=PdfReader(entrega)
    exigir(len(pdf_entrega.pages)==1,'Documento do AVA deve ter uma página.')
    links=[a.get_object().get('/A',{}).get('/URI','') for p in pdf_entrega.pages for a in p.get('/Annots',[])]
    exigir(estado['url'] in links and 'https://github.com/eduardofhabib/projeto-grupo11' in links,
        'Documento do AVA precisa ter os dois links clicáveis.')
    contribuicoes=audit_contribuicoes()
    contribuicoes_ok=all(v['commits_com_alteracoes']>0 for v in contribuicoes.values())
    pendencias=[]
    if not video_ok:pendencias.append('Conferir duração, acesso sem login e participação dos dois no vídeo publicado.')
    if not contribuicoes_ok:pendencias.append('Nícolas precisa registrar uma contribuição real com alterações, por sua própria conta.')
    arquivos += [executivo,slides,entrega,VIDEO/'publicacao.json',ROOT/'docs/roteiro_pitch.pdf',filme,EDA/'resumo_final_eda.json']
    registro={'etapa':'Entrega final','artefatos_tecnicos':'ok','entrega_completa':not pendencias,
        'historico_verificado_ate':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'notebooks':notebooks,'graficos_individuais':len(tipos),'tipos':sorted(set(tipos.values())),
        'pngs_notebook':len(resumo['figuras']),'graficos_painel_final':len(painel['eixos']),
        'resumo_executivo_paginas':1,'slides':len(prs.pages),'video_base_duracao_segundos':duracao,
        'video_real':estado,'historico_contribuicoes':contribuicoes,'pendencias':pendencias,
        'sha256_artefatos':{p.relative_to(ROOT).as_posix():sha256(p,texto_lf=True) for p in arquivos}}
    (EDA/'checklist_entrega_final.json').write_text(json.dumps(registro,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Artefatos técnicos aprovados: 3 notebooks, 8 SQL, 6 gráficos de 5 tipos, antes/depois, painel, PDFs e vídeo-base.')
    for p in pendencias:print('PENDENTE:',p)
    if args.exigir_entrega_completa:exigir(not pendencias,'Ainda há pendências reais de envio; consulte checklist_entrega_final.json.')


if __name__=='__main__':
    main()
