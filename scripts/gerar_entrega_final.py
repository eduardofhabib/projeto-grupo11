"""Gera resumo executivo, slides, roteiro, PPTX e diagrama a partir da EDA executada."""
import json
from pathlib import Path
import textwrap
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd
from PIL import Image as PILImage
import pymupdf
from pptx import Presentation
from pptx.util import Inches
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, PageBreak

ROOT=Path(__file__).resolve().parents[1]
DOC=ROOT/'docs'
OUT=ROOT/'dados/tratados/eda'
ASSETS=DOC/'assets'
VIDEO=DOC/'pitch_video'
REPO='https://github.com/eduardofhabib/projeto-grupo11'
NAVY='#153049'; TEAL='#087F8C'; LIGHT='#EFF5F9'; GRAY='#52667A'


def video_publicado():
    path = VIDEO/'publicacao.json'
    return json.loads(path.read_text(encoding='utf-8')).get('url') if path.exists() else None


def fmt(x,casas=0):
    return f'{x:,.{casas}f}'.replace(',','_').replace('.',',').replace('_','.')


def fala(slide,nome,duracao,titulo,texto,grafico=None):
    return {'slide':slide,'integrante':nome,'duracao_planejada_segundos':duracao,
        'titulo':titulo,'fala':textwrap.dedent(texto).strip().replace('\n',' '),'grafico':grafico}


def roteiro():
    return [
    fala(1,'Eduardo',35,'A média fica 40% acima do salário típico no Brasil', '''
        Se você fosse negociar seu primeiro salário em tecnologia, usaria uma média encontrada na internet?
        No nosso recorte do Brasil, ela fica quarenta por cento acima da mediana. Isso já muda bastante a expectativa.
        Eu sou o Eduardo, e o nosso projeto foi feito com o Nícolas.
        A gente quer ajudar estudantes e profissionais de TI a comparar salários com mais contexto.
        A ideia principal é simples: antes de usar um número como referência, olhe o país, a modalidade e o perfil de quem respondeu.
    '''),
    fala(2,'Nícolas',25,'112.160 respostas preservadas, do dado bruto à análise', '''
        Eu sou o Nícolas. A gente reuniu duas edições da pesquisa pública do Stack Overflow e dados do Banco Mundial.
        Depois da limpeza e da integração, ficaram cento e doze mil cento e sessenta respostas.
        Conferimos as junções e os cálculos. No Brasil, em dois mil e vinte e cinco, temos seiscentos e nove salários válidos.
    '''),
    fala(3,'Eduardo',55,'A média brasileira é USD 40.775; a mediana, USD 29.126', '''
        Aqui aparece o primeiro problema de usar uma referência única.
        Nesse gráfico, a maior parte dos salários está mais à esquerda, enquanto alguns valores altos esticam a distribuição para a direita.
        A média chega perto de quarenta mil e oitocentos dólares por ano. A mediana fica em aproximadamente vinte e nove mil e cem.
        A mediana é o valor que divide as respostas ao meio: metade fica abaixo e metade acima.
        Por isso, ela é uma referência mais resistente aos valores muito altos.
        A nossa hipótese era que a média superaria a mediana em pelo menos vinte por cento. No recorte, a diferença chegou a quarenta por cento.
        Então, para orientar uma negociação, a gente recomenda começar pela mediana e olhar também a faixa dos valores, em vez de tratar a média como salário esperado.
    ''','01_distribuicao_salarios_brasil_2025.png'),
    fala(4,'Nícolas',50,'A mediana no Brasil sobe 20,1% entre as duas edições', '''
        Quando comparamos as duas edições, a mediana brasileira passa de cerca de vinte e quatro mil e duzentos para vinte e nove mil e cem dólares anuais.
        É uma diferença nominal de vinte vírgula um por cento.
        Mas tem um cuidado essencial: não estamos acompanhando as mesmas pessoas. São grupos diferentes respondendo em anos diferentes.
        Também não descontamos inflação nem isolamos o efeito do câmbio.
        Por isso, esse gráfico não permite dizer que cada desenvolvedor recebeu um aumento desse tamanho, nem que houve esse ganho de poder de compra.
        O resultado confirma a nossa hipótese sobre a mediana observada nas duas amostras.
        Na prática, ele reforça que a referência precisa ter ano e moeda definidos, além de um número de respostas suficiente para a comparação.
    ''','02_mediana_brasil_por_edicao.png'),
    fala(5,'Eduardo',55,'Remoto supera híbrido em USD 9.101 por ano na amostra', '''
        Agora a gente separa os salários por modalidade no Brasil, em dois mil e vinte e cinco.
        Entre quem declarou trabalho remoto, a mediana ficou em aproximadamente trinta e seis mil e quatrocentos dólares anuais.
        No grupo híbrido, ficou perto de vinte e sete mil e trezentos. São cerca de nove mil e cem dólares de diferença por ano.
        Temos duzentos e setenta e oito salários no primeiro grupo e cento e vinte e oito no segundo.
        Isso descreve os respondentes. Não significa que trocar de modalidade vai provocar esse ganho.
        Experiência, cargo, empresa e contratação no exterior podem influenciar o resultado.
        A gente também abriu o recorte por tempo de programação e encontrou diferenças de perfil.
        Então a recomendação é comparar propostas semelhantes e olhar o pacote total: moeda, vínculo, benefícios e exigência presencial.
    ''','03_modalidade_brasil_2025.png'),
    fala(6,'Nícolas',50,'Países com maior PIB PPC tendem a ter maior mediana salarial', '''
        Neste gráfico, cada ponto é um país, e o Brasil está destacado.
        Selecionamos quarenta e um países com pelo menos cem salários e indicador econômico disponível.
        A associação entre a posição do país no indicador econômico e na mediana salarial ficou em zero vírgula noventa.
        Isso mostra uma associação positiva forte dentro desse recorte: países com valores maiores no indicador tendem a apresentar medianas maiores.
        Mas o indicador é do país, não da renda de cada pessoa. E associação não prova uma causa.
        Outro cuidado: os salários estão em dólares americanos, enquanto o indicador econômico está em dólares internacionais de paridade de poder de compra.
        A gente mantém as medidas separadas. Não divide uma pela outra nem afirma que esse gráfico mede o poder de compra do salário.
    ''','04_pib_e_mediana_paises_2025.png'),
    fala(7,'Eduardo',60,'Três decisões melhores: referência, proposta e tecnologia', '''
        A partir dessas evidências, a gente propõe três ações.
        Primeiro, para quem orienta carreira: montar referências com mediana e faixa de salários, separando país, modalidade e experiência, sempre mostrando quantas pessoas responderam.
        Segundo, para quem vai negociar uma proposta: comparar o pacote inteiro. Dois valores parecidos podem ter riscos e benefícios diferentes quando mudam a moeda, o contrato e a frequência presencial.
        Terceiro, para quem está escolhendo o que estudar: combinar salários com vagas, fundamentos e interesse de carreira.
        A nossa hipótese de que usuários de Python teriam mediana maior que os de JavaScript foi refutada: os valores ficaram próximos, com Python um pouco abaixo.
        Além disso, duzentas e quinze pessoas aparecem nos dois grupos. Uma linguagem, sozinha, não explica a remuneração.
        O objetivo dessas ações é reduzir comparações enganosas, e não transformar uma pesquisa voluntária numa tabela de salário garantido.
    '''),
    fala(8,'Nícolas',40,'Use os dados como referência contextual, com seus limites', '''
        Para fechar, a pesquisa é voluntária, os salários são autodeclarados e há respostas sem salário.
        A limpeza também influencia os valores: quando mantemos todos os salários positivos, a mediana brasileira fica um pouco menor.
        Os resultados ajudam a comparar referências, mas não representam automaticamente todos os profissionais de TI.
        A mensagem que fica é esta: use a mediana com contexto. Antes de decidir, confira quem está sendo comparado, em qual ano e em qual moeda.
        Obrigado. O repositório reúne os dados, os notebooks e as conferências.
    ''')]


def clean(txt):
    return txt.replace('ρ','rho').replace('≥','>=').replace('−','-')


def texto(c,txt,x,y,w,size=10,color=NAVY,bold=False,leading=None):
    style=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',
        fontSize=size,leading=leading or size*1.35,textColor=colors.HexColor(color))
    para=Paragraph(clean(txt),style)
    _,h=para.wrap(w,10000)
    para.drawOn(c,x,y-h)
    return y-h


def imagem(c,path,x,y,w,h):
    c.drawImage(str(path),x,y,width=w,height=h,preserveAspectRatio=True,anchor='c',mask='auto')


def figuras_executivo():
    import sqlite3
    with sqlite3.connect((ROOT/'dados/projeto.db').as_uri()+'?mode=ro',uri=True) as con:
        sal=pd.read_sql_query("SELECT salario_anual_usd_limpo AS salario FROM vw_survey_integrado "
            "WHERE country_code='BRA' AND survey_year=2025 AND salario_anual_usd_limpo IS NOT NULL",con).salario
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False})
    fig,ax=plt.subplots(figsize=(8,2.55))
    ax.hist(sal,bins=35,color=TEAL,alpha=.85)
    ax.axvline(sal.median(),color='#0F766E',lw=2,label=f'Mediana: USD {fmt(sal.median())}')
    ax.axvline(sal.mean(),color='#C2410C',ls='--',label=f'Média: USD {fmt(sal.mean())}')
    ax.set(xlabel='Salário anual declarado (USD/ano)',ylabel='Respondentes (pessoas)',
        title='A média fica 40,0% acima da mediana no Brasil em 2025')
    ax.legend(fontsize=8)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:fmt(x)))
    fig.tight_layout(); fig.savefig(ASSETS/'executivo_distribuicao.png',dpi=180); plt.close(fig)
    mod=pd.read_csv(OUT/'modalidades_brasil_2025.csv').set_index('modalidade').loc[['Remoto','Híbrido','Presencial']]
    fig,ax=plt.subplots(figsize=(8,2.55))
    ax.barh(mod.index,mod.mediana,color=[TEAL,'#94A3B8','#94A3B8'])
    for i,row in enumerate(mod.itertuples()):
        ax.text(row.mediana+800,i,f'USD {fmt(row.mediana)} | n={row.n}',va='center',fontsize=8)
    ax.invert_yaxis(); ax.set_xlim(0,56000)
    ax.set(xlabel='Mediana salarial (USD/ano)',ylabel='Modalidade (categoria)',
        title='Remoto supera híbrido em USD 9.101/ano na amostra de 2025')
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:fmt(x)))
    fig.tight_layout(); fig.savefig(ASSETS/'executivo_modalidade.png',dpi=180); plt.close(fig)


def executivo(resumo):
    c=canvas.Canvas(str(DOC/'resumo_executivo.pdf'),pagesize=A4)
    c.setTitle('Resumo executivo — Mercado de trabalho em TI — Grupo 11')
    c.setAuthor('Grupo 11')
    w,h=A4
    texto(c,'GRUPO 11 / DATA SCIENCE / ENTREGA FINAL',43,h-32,w-86,8,TEAL,True)
    texto(c,'Salários em TI: compare medianas com contexto',43,h-50,w-86,20,bold=True)
    texto(c,'Eduardo Fernandes Habib Vieira · RA 2310935 | Nícolas Amaral de Almeida · RA 2310794',43,h-83,w-86,7.5)
    texto(c,'<b>Para estudantes, profissionais e orientação de carreira.</b> '+escape(resumo['big_idea']),43,h-106,w-86,10)
    imagem(c,ASSETS/'executivo_distribuicao.png',43,465,w-86,170)
    imagem(c,ASSETS/'executivo_modalidade.png',43,282,w-86,170)
    texto(c,'O que fazer com esses resultados',43,274,w-86,11,bold=True)
    y=253
    for txt in [
        '<b>Orientação de carreira:</b> use mediana e quartis por país, modalidade e experiência; registre n e moeda para oferecer uma referência comparável.',
        '<b>Negociação:</b> compare pacote total, vínculo e exposição ao câmbio; a diferença remota não é promessa de ganho ao mudar de modalidade.',
        '<b>Escolha de tecnologia:</b> combine demanda de vagas, fundamentos e interesse. Python não superou JavaScript na mediana, e os grupos se sobrepõem.']:
        y=texto(c,txt,43,y,w-86,9)-5
    y=texto(c,'Limites e alcance',43,y-2,w-86,10,bold=True)-4
    texto(c,'Amostra voluntária e salários autodeclarados; ausência de salários; cortes de limpeza; sem ajuste completo por cargo/empresa, inflação ou câmbio. Em 2025: 609 salários limpos no Brasil. Remoto n=278; híbrido n=128. Não generalizamos para toda a população nem inferimos causalidade.',43,y,w-86,8)
    texto(c,'Fonte dos dois gráficos: Stack Overflow Developer Survey 2025, snapshot de 01/12/2026; variável salarial limpa, sem imputação. Contexto entre países: Banco Mundial, NY.GDP.PCAP.PP.CD. USD e dólar internacional PPC são unidades distintas.',43,62,w-86,7)
    texto(c,f'<link href="{REPO}" color="{TEAL}"><u>{REPO}</u></link>',43,30,w-86,8)
    if video_publicado():
        texto(c,f'Apresentação: <link href="{video_publicado()}" color="{TEAL}"><u>{video_publicado()}</u></link>',43,17,w-86,8)
    c.save()


def slides_pdf(roteiro):
    path=DOC/'pitch_slides.pdf'
    c=canvas.Canvas(str(path),pagesize=(1280,720))
    c.setTitle('Pitch — Referências salariais em TI — Grupo 11')
    c.setAuthor('Grupo 11')
    for s in roteiro:
        c.setFillColor(colors.HexColor('#FAFCFD')); c.rect(0,0,1280,720,stroke=0,fill=1)
        c.setFillColor(colors.HexColor(TEAL)); c.rect(0,0,12,720,stroke=0,fill=1)
        texto(c,'GRUPO 11  /  MERCADO DE TRABALHO EM TI',52,684,1176,12,TEAL,True)
        texto(c,s['titulo'],52,647,1170,32,bold=True,leading=38)
        if s['grafico']:
            imagem(c,ROOT/'figuras'/s['grafico'],45,88,1190,465)
        elif s['slide']==1:
            texto(c,'40,0%',60,528,650,112,TEAL,True)
            texto(c,'de diferença entre média e mediana',65,388,800,27,bold=True)
            texto(c,'Brasil · 2025 · 609 salários válidos',65,337,900,21,GRAY)
            texto(c,'Mediana: USD 29.126/ano  |  Média: USD 40.775/ano',65,283,1130,24)
            texto(c,'Uma referência útil precisa de país, modalidade e perfil.',65,205,1100,26,bold=True)
            texto(c,'Eduardo Fernandes Habib Vieira · RA 2310935<br/>Nícolas Amaral de Almeida · RA 2310794',65,137,1100,15)
        elif s['slide']==2:
            blocos=[('FONTES','Surveys 2024/25<br/>Banco Mundial'),('LIMPEZA','Tipos, ausentes<br/>e sinalizados'),('INTEGRAÇÃO','País + ano<br/>sem multiplicar'),('BANCO','SQLite + 8 SQL<br/>conferidos'),('ANÁLISE','Perguntas<br/>e recomendações')]
            for i,(titulo,body) in enumerate(blocos):
                x=54+i*242
                c.setFillColor(colors.HexColor(LIGHT)); c.roundRect(x,332,218,162,14,stroke=0,fill=1)
                texto(c,titulo,x+16,472,186,17,TEAL,True)
                texto(c,body,x+16,426,186,18)
                if i<4: texto(c,'→',x+222,421,25,20)
            texto(c,'112.160 respostas preservadas',65,275,1100,31,bold=True)
            texto(c,'609 salários válidos no Brasil em 2025; sem preencher salários ausentes.',65,211,1100,22)
            texto(c,'Conferências: integridade do banco, chaves, contagens e SQL × Pandas.',65,155,1100,20,GRAY)
        elif s['slide']==7:
            itens=[('1','Orientação de carreira','Compare medianas e faixas por país, modalidade e experiência.'),
                   ('2','Negociação de proposta','Avalie moeda, vínculo, benefícios e frequência presencial.'),
                   ('3','Escolha de tecnologia','Combine salários, vagas e fundamentos; linguagens se sobrepõem.')]
            for i,(numero,titulo,body) in enumerate(itens):
                y=520-i*140
                texto(c,numero,65,y,70,42,TEAL,True)
                texto(c,titulo,150,y,1050,26,bold=True)
                texto(c,body,150,y-49,1040,21)
        else:
            itens=['Pesquisa voluntária e salários autodeclarados.',
                   'Ausentes e regras de limpeza alteram o recorte.',
                   'Associações não isolam cargo, empresa ou efeitos causais.',
                   'Anos e unidades diferentes exigem cuidado.']
            for i,txt in enumerate(itens): texto(c,txt,68,523-i*73,1140,23)
            texto(c,'Antes de decidir: quem, onde, quando e em qual moeda?',65,183,1150,25,TEAL,True)
            texto(c,f'<link href="{REPO}" color="{TEAL}"><u>{REPO}</u></link>',65,123,1150,18)
            if video_publicado():
                texto(c,f'Vídeo: <link href="{video_publicado()}" color="{TEAL}"><u>{video_publicado()}</u></link>',65,94,1150,16)
        c.setStrokeColor(colors.HexColor('#DFE8F0')); c.line(52,68,1228,68)
        fonte='Stack Overflow Developer Survey 2024/2025 e Banco Mundial · Snapshot 01/12/2026 · Amostra voluntária'
        texto(c,fonte,52,52,1110,10,GRAY)
        texto(c,f'{s["slide"]}/8',1170,52,60,10,GRAY)
        c.showPage()
    c.save()
    d=pymupdf.open(path)
    for i,page in enumerate(d):
        page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False).save(VIDEO/f'slide_{i+1:02d}.png')


def roteiro_arquivos(roteiro):
    inicio=0
    md=['# Roteiro do pitch — Eduardo e Nícolas','',
        'Duração planejada: **6min10s**. O tempo é uma referência: ensaiem em voz alta, mirando entre 5 e 7 minutos.',
        'Texto para falar com suas próprias palavras; leiam os números, entendam os limites e revisem as interpretações antes de gravar.',
        'Ambos devem falar e aparecer em câmera. O vídeo-base não contém a participação real dos integrantes.','',
        '| Slide | Tempo | Quem fala | Mensagem |','|---|---|---|---|']
    for s in roteiro:
        s['inicio_segundos']=inicio
        fim=inicio+s['duracao_planejada_segundos']
        s['fim_segundos']=fim
        tempo=f'{inicio//60:02d}:{inicio%60:02d}–{fim//60:02d}:{fim%60:02d}'
        md.append(f'| {s["slide"]} | {tempo} | {s["integrante"]} | {s["titulo"]} |')
        inicio=fim
    for s in roteiro:
        md.extend(['',f'## Slide {s["slide"]} — {s["integrante"]}', '',s['fala'],'',
            '*Orientação:* olhe para a câmera no início e no fechamento. Aponte o gráfico ao citar a evidência; faça uma pausa curta depois do número principal.'])
    md.extend(['','## Como soar natural','',
        '- Ensaiem por blocos de ideias; adaptem expressões que vocês não usariam numa conversa.',
        '- Falem como se estivessem orientando um colega a avaliar uma proposta de trabalho.',
        '- Digam os valores arredondados; os números exatos já estão nos slides.',
        '- Façam pausas nas trocas de slide, sem correr para decorar o texto.',
        '- Mantenham microfone próximo, câmera na altura dos olhos e ambiente silencioso.',
        '- Se errarem, retomem a frase e cortem a repetição. Não é preciso gravar tudo de uma vez.','',
        '## Gravação e publicação','',
        '1. Abra `pitch_slides.pptx` no PowerPoint e use **Gravar apresentação**, com câmera e microfone. O roteiro está nas notas.',
        '2. Eduardo grava os slides 1, 3, 5 e 7; Nícolas grava 2, 4, 6 e 8. Os dois precisam aparecer ao menos uma vez.',
        '3. Exporte em MP4, 1080p. Confira duração, som, câmera e a leitura dos gráficos.',
        '4. Publique no YouTube como não listado ou no Drive com **qualquer pessoa com o link**.',
        '5. Teste o endereço numa janela anônima e registre usando `scripts/registrar_video.py`.',
        '6. Copie o link do repositório e do vídeo para o campo da tarefa no AVA.','',
        '## Perguntas para o ensaio de arguição','',
        '- Por que a mediana difere da média? Valores altos puxam a média; a distribuição é assimétrica.',
        '- Remoto causa aumento salarial? Não: cargo, empresa e experiência podem explicar parte da diferença.',
        '- O que mudou na sensibilidade? Mediana original positiva: USD 27.306, n=639; limpa: USD 29.126, n=609.',
        '- As pessoas de 2024 e 2025 são as mesmas? Não; são dois cortes transversais.',
        '- Python e JavaScript são grupos separados? Não; 215 pessoas declararam as duas linguagens.',
        '- Por que não dividir salário por PIB PPC? As unidades monetárias são diferentes.',
        '- O PIB é repetido na correlação? Não: cada país é um único ponto e tem o mesmo peso.',
        '- Qual é a contribuição de cada um? Respondam com o trabalho realmente feito e confiram o histórico.'])
    (DOC/'roteiro_pitch.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    config={'duracao_planejada_segundos':inicio,'tipo':'roteiro_para_gravacao_real',
        'participacao_real_gravada':False,'blocos':roteiro}
    (VIDEO/'roteiro.json').write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    style=ParagraphStyle('body',fontName='Helvetica',fontSize=11,leading=16,textColor=colors.HexColor(NAVY))
    title=ParagraphStyle('title',parent=style,fontName='Helvetica-Bold',fontSize=19,leading=25,spaceAfter=15)
    story=[Paragraph('Roteiro do pitch — Grupo 11',title),Paragraph('Eduardo e Nícolas · 6min10s planejados · revisar e ensaiar com suas próprias palavras',style),Spacer(1,15)]
    for s in roteiro:
        story.extend([Paragraph(f'Slide {s["slide"]} — {s["integrante"]} — {s["duracao_planejada_segundos"]} segundos',title),
            Paragraph(escape(s['titulo']),style),Spacer(1,12),Paragraph(escape(s['fala']),style),Spacer(1,18)])
    SimpleDocTemplate(str(DOC/'roteiro_pitch.pdf'),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=48,bottomMargin=48).build(story)
    # PPTX com imagem em tela cheia e notas de fala; útil para gravação real no PowerPoint.
    prs=Presentation(); prs.slide_width=Inches(13.333333); prs.slide_height=Inches(7.5)
    for s in roteiro:
        slide=prs.slides.add_slide(prs.slide_layouts[6])
        slide.shapes.add_picture(str(VIDEO/f'slide_{s["slide"]:02d}.png'),0,0,width=prs.slide_width,height=prs.slide_height)
        slide.notes_slide.notes_text_frame.text=f'{s["integrante"]} | {s["duracao_planejada_segundos"]} s\n\n{s["fala"]}'
    prs.save(str(DOC/'pitch_slides.pptx'))


def diagrama():
    fig,ax=plt.subplots(figsize=(12,8)); ax.set(xlim=(0,12),ylim=(0,8)); ax.axis('off')
    nodes={
        'a':(2.6,7,'FONTES PÚBLICAS\nSurveys 2024/2025 + schemas'),
        'b':(9.4,7,'CONTEXTO ECONÔMICO\nBanco Mundial: país + ano'),
        'c':(6,5.6,'01 · EXTRAÇÃO E INTEGRAÇÃO\nLimpeza, concat, merge e join\n112.160 respostas; auditorias'),
        'd':(6,3.9,'02 · BANCO SQLITE\n5 tabelas, chaves, 8 consultas\nVIEW final + SQL × Pandas'),
        'e':(6,2.2,'03 · ANÁLISE E VISUALIZAÇÃO\n5 hipóteses, 6 gráficos de 5 tipos\nSensibilidade, antes/depois e painel'),
        'f':(6,.6,'COMUNICAÇÃO E DECISÃO\nResumo executivo, slides e roteiro\nGravação real e publicação do pitch')}
    for key,(x,y,label) in nodes.items():
        box=FancyBboxPatch((x-2.45,y-.48),4.9,.96,boxstyle='round,pad=.08',facecolor=LIGHT,edgecolor=TEAL,lw=1.5)
        ax.add_patch(box); ax.text(x,y,label,ha='center',va='center',fontsize=10,color=NAVY)
    for origem,destino in [('a','c'),('b','c'),('c','d'),('d','e'),('e','f')]:
        x1,y1,_=nodes[origem]; x2,y2,_=nodes[destino]
        ax.annotate('',(x2,y2+.52),(x1,y1-.52),arrowprops={'arrowstyle':'->','color':TEAL,'lw':1.5})
    fig.suptitle('Pipeline reproduzível — Grupo 11',fontsize=18,fontweight='bold',color=NAVY)
    fig.tight_layout(); fig.savefig(DOC/'diagrama_fluxo.png',dpi=180); fig.savefig(DOC/'diagrama_fluxo.pdf'); plt.close(fig)


def main():
    ASSETS.mkdir(exist_ok=True); VIDEO.mkdir(exist_ok=True)
    resumo=json.loads((OUT/'resumo_final_eda.json').read_text(encoding='utf-8'))
    figuras_executivo(); executivo(resumo)
    r=roteiro(); slides_pdf(r); roteiro_arquivos(r); diagrama()
    if video_publicado():
        from gerar_documento_ava import main as documento_ava
        documento_ava()
    print('Gerados: resumo executivo (1 página), 8 slides PDF/PPTX, roteiro PDF/MD e diagrama PDF/PNG.')


if __name__=='__main__':
    main()
