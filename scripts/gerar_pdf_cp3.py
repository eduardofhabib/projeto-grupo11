"""Gera o documento de entrega CP3 no padrão visual dos PDFs CP1 e CP2."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

import nbformat
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (BaseDocTemplate, Frame, Image, NextPageTemplate,
    PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/eduardofhabib/projeto-grupo11'
DESTINO = ROOT/'docs/CP3 - perguntas hipoteses e rascunho do painel.pdf'
NAVY, TEAL, LIGHT = '#153049', '#008C99', '#EEF4F9'


def main():
    resumo=json.loads((ROOT/'dados/tratados/eda/resumo_cp3.json').read_text(encoding='utf-8'))
    contagens=[]
    for p in sorted((ROOT/'notebooks').glob('0[123]_*.ipynb')):
        n=nbformat.read(p,as_version=4)
        codes=[c for c in n.cells if c.cell_type=='code' and c.source.strip()]
        assert [c.execution_count for c in codes]==list(range(1,len(codes)+1)), f'Execute {p.name}'
        assert not any(o.output_type=='error' for c in codes for o in c.outputs)
        contagens.append(len(codes))
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='TitleCP',fontName='Helvetica-Bold',fontSize=24,leading=27,textColor=colors.HexColor(NAVY),spaceAfter=8))
    styles.add(ParagraphStyle(name='SectionCP',fontName='Helvetica-Bold',fontSize=11,leading=14,textColor=colors.HexColor(NAVY),spaceBefore=11,spaceAfter=6))
    styles.add(ParagraphStyle(name='BodyCP',fontName='Helvetica',fontSize=9,leading=13,textColor=colors.HexColor(NAVY),spaceAfter=7))
    styles.add(ParagraphStyle(name='SmallCP',parent=styles['BodyCP'],fontSize=8,leading=11,spaceAfter=3))
    styles.add(ParagraphStyle(name='LabelCP',parent=styles['SmallCP'],fontName='Helvetica-Bold',textColor=colors.HexColor(TEAL)))
    styles.add(ParagraphStyle(name='HeadCP',parent=styles['SmallCP'],fontName='Helvetica-Bold',textColor=colors.white))
    def p(txt,style='BodyCP'):
        # Helvetica suporta os nomes portugueses; traduz símbolos matemáticos para texto.
        txt=txt.replace('ρ','rho').replace('≥','>=').replace('−','-').replace('×','x')
        return Paragraph(txt,styles[style])
    def section(txt): return p(txt,'SectionCP')
    def table(headers,rows,widths):
        data=[[p(h,'HeadCP') for h in headers]]+[[p(str(v),'SmallCP') for v in row] for row in rows]
        t=Table(data,colWidths=widths,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(NAVY)),
            ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor(LIGHT)]),
            ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),
            ('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),
            ('BOTTOMPADDING',(0,0),(-1,-1),7)]))
        return t
    def footer(canvas,doc):
        w,h=canvas._pagesize
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor('#DFE8F0')); canvas.line(43,38,w-43,38)
        canvas.setFont('Helvetica',7); canvas.setFillColor(colors.HexColor('#577391'))
        canvas.drawString(43,25,'GRUPO 11  |  DATA SCIENCE  |  CP3')
        canvas.drawRightString(w-43,25,f'08/12/2026  -  {doc.page}/3')
        canvas.restoreState()
    doc=BaseDocTemplate(str(DESTINO),pagesize=A4,title='CP3 - Perguntas, hipóteses e rascunho do painel - Grupo 11',
        author='Grupo 11 - Eduardo Fernandes Habib Vieira e Nícolas Amaral de Almeida',
        leftMargin=55,rightMargin=43,topMargin=48,bottomMargin=51)
    doc.addPageTemplates([
        PageTemplate(id='portrait',frames=[Frame(55,51,A4[0]-98,A4[1]-99,id='p',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer,pagesize=A4),
        PageTemplate(id='landscape',frames=[Frame(43,48,landscape(A4)[0]-86,landscape(A4)[1]-85,id='l',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer,pagesize=landscape(A4))])
    largura=A4[0]-98
    story=[p('UniEVANGÉLICA / ENGENHARIA DE SOFTWARE / GRUPO 11','LabelCP'),Spacer(1,9),
        p('CP3: Perguntas, hipóteses<br/>e rascunho do painel','TitleCP'),
        p('Data Science · Semana 18 · Documento de entrega · 08 de dezembro de 2026','SmallCP'),Spacer(1,10),
        table(['INTEGRANTES','RA'],[['Eduardo Fernandes Habib Vieira','2310935'],['Nícolas Amaral de Almeida','2310794']],[largura-95,95]),
        section('Nosso projeto'),p('Damos continuidade à análise do <b>mercado de trabalho em TI</b>, com o Stack Overflow Developer Survey 2024/2025 e o PIB per capita PPC do Banco Mundial. Neste CP3, concluímos o ETL SQL e apresentamos cinco perguntas com hipóteses, primeiras análises e um painel provisório.'),
        p('<b>Pergunta-guia:</b> como os salários declarados variam por país e edição e quais tecnologias se associam aos maiores salários no Brasil?')]
    box=Table([[p('REPOSITÓRIO DO PROJETO — LINK PRINCIPAL DA ENTREGA','LabelCP')],
        [p(f'<link href="{REPO}" color="{TEAL}"><u><b>{REPO}</b></u></link>')],
        [p('Notebooks executados, banco SQLite, SQL, resultados e gráficos exportados.','SmallCP')]],colWidths=[largura])
    box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(LIGHT)),('LINEBEFORE',(0,0),(0,-1),2,colors.HexColor(TEAL)),('LEFTPADDING',(0,0),(-1,-1),11),('TOPPADDING',(0,0),(-1,0),9),('BOTTOMPADDING',(0,-1),(-1,-1),9)]))
    story += [box,section('O que entregamos no repositório'),table(['ARQUIVO / PASTA','CONTEÚDO ENTREGUE'],[
        ['02_etl_sql.ipynb','Concluído: oito consultas, VIEW final, conferências de Q1 e Q5 com Pandas.'],
        ['03_eda_visualizacao.ipynb','Versão parcial: cinco hipóteses, análise univariada/bivariada, público-alvo e Big Idea.'],
        ['figuras/','Cinco gráficos individuais e um rascunho com quatro gráficos; todos em PNG.'],
        ['dados/tratados/eda/','Estatísticas, cobertura, hipóteses e evidências numéricas exportadas.'],
        ['scripts/','Execução dos três notebooks, geração deste PDF e verificação do CP3.']],[175,largura-175]),
        section('Como concluímos o ETL SQL'),p('Q1: contagens e médias por edição; Q2: JOIN entre três tabelas e HAVING; Q3: qualidade e chaves; Q4: CASE WHEN e UPPER/TRIM; Q5: mediana com CTE e janela; Q6: RANK; Q7: comparação entre edições com LAG; Q8: CTE recursiva para linguagens. A VIEW <b>vw_survey_integrado</b> alimenta a EDA e preserva <b>112.160 respostas</b>.'),
        PageBreak(),p('PERGUNTAS, RESULTADOS E CONFERÊNCIA','LabelCP'),section('Nossas cinco hipóteses e seus status provisórios'),
        p('As hipóteses e os critérios estão escritos antes da leitura dos dados no notebook 03. Os status descrevem esta amostra e não equivalem a prova causal ou significância estatística.')]
    perguntas=[
        'A média representa bem o salário típico no Brasil? H1: média pelo menos 20% maior que a mediana (2025).',
        'A mediana nominal aumentou? H2: mediana brasileira de 2025 maior que a de 2024.',
        'Remoto apresenta mediana maior? H3: remoto supera híbrido no Brasil em 2025.',
        'Contexto econômico acompanha os salários? H4: correlação de postos por país >= 0,50 em 2025.',
        'Python tem mediana maior? H5: Python supera JavaScript no Brasil em 2025.']
    for pergunta,h in zip(perguntas,resumo['hipoteses']):
        story.extend([p('<b>'+escape(pergunta)+'</b>','SmallCP'),
            p('<b>Status: '+h['status_provisorio']+'.</b> '+escape(h['evidencia']),'SmallCP'),Spacer(1,8)])
    story += [section('Público-alvo e Big Idea — primeira versão'),
        p('<b>Público:</b> estudantes e profissionais de TI no Brasil e equipes de orientação de carreira, para escolher referências salariais com contexto.'),
        p('<b>Big Idea:</b> '+escape(resumo['big_idea'])),section('Validação e limites'),
        p(f'Os notebooks 01, 02 e 03 executaram integralmente em kernels novos, com <b>{contagens[0]}, {contagens[1]} e {contagens[2]} células de código</b>, respectivamente. Q1 e Q5 concordam com Pandas; Q8 também foi conferida com o agrupamento da EDA. A carga mantém zero duplicidades, chaves órfãs e divergências de integração.'),
        p('Os gráficos têm títulos de conclusão, eixos com unidades e fonte. A amostra é voluntária e há salários ausentes; comparações não controlam cargo/experiência, nem inflação/câmbio. Linguagens se sobrepõem. Salário em USD e PIB em dólar internacional PPC são medidas diferentes.'),
        p('<b>Próxima etapa:</b> revisar as interpretações com o grupo, aprofundar sensibilidade e controles de perfil e preparar a entrega final com painel definitivo, resumo executivo e pitch. O envio do link no AVA é separado da publicação no GitHub.','SmallCP'),
        NextPageTemplate('landscape'),PageBreak(),p('RASCUNHO DO PAINEL FINAL — CP3','LabelCP'),
        p('Quatro gráficos que sustentam a história','SectionCP')]
    img=Image(str(ROOT/'figuras/06_rascunho_painel_cp3.png'))
    img._restrictSize(landscape(A4)[0]-86,430)
    story += [img,p('Leitura: distribuição e diferença entre média/mediana; comparação nominal entre edições; modalidade no Brasil; associação entre países. Os cinco gráficos individuais estão disponíveis em figuras/.','SmallCP')]
    doc.build(story)
    print(f'PDF gerado: {DESTINO.relative_to(ROOT)}')


if __name__=='__main__':
    main()
