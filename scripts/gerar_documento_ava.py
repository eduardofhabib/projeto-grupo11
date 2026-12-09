"""Documento de entrega de uma página com os dois links e os oito itens solicitados."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/eduardofhabib/projeto-grupo11'
NAVY, TEAL = '#153049', '#087F8C'


def main():
    estado = json.loads((ROOT/'docs/pitch_video/publicacao.json').read_text(encoding='utf-8'))
    video = estado['url']
    seconds = estado.get('duracao_segundos')
    duracao = f'{seconds // 60}min{seconds % 60:02d}s' if seconds else 'conferir duração'
    arquivo = ROOT/'docs/entrega_final_ava.pdf'
    c = canvas.Canvas(str(arquivo), pagesize=A4)
    c.setTitle('Entrega final — Grupo 11 — Data Science')
    c.setAuthor('Eduardo Fernandes Habib Vieira e Nícolas Amaral de Almeida')
    w, h = A4
    body = ParagraphStyle('body', fontName='Helvetica', fontSize=9, leading=12, textColor=colors.HexColor(NAVY))

    def p(texto, x, y, width=w-86, size=9, bold=False, color=NAVY):
        style = ParagraphStyle('line', parent=body, fontSize=size, leading=size*1.3,
            fontName='Helvetica-Bold' if bold else 'Helvetica', textColor=colors.HexColor(color))
        item = Paragraph(texto, style)
        _, height = item.wrap(width, 10000)
        item.drawOn(c, x, y-height)
        return y-height

    p('UniEVANGÉLICA / ENGENHARIA DE SOFTWARE / DATA SCIENCE',43,h-35,size=8,bold=True,color=TEAL)
    p('Entrega final — Grupo 11',43,h-57,size=22,bold=True)
    p('Mercado de trabalho em TI · Semana 19 · 09/12/2026',43,h-92,size=10)
    p('Eduardo Fernandes Habib Vieira — RA 2310935<br/>Nícolas Amaral de Almeida — RA 2310794',43,h-117,size=9)

    y = h-165
    for label,url in [('REPOSITÓRIO DO PROJETO',REPO),('VÍDEO DO PITCH',video)]:
        c.setFillColor(colors.HexColor('#EFF5F9'))
        c.roundRect(43,y-52,w-86,52,5,stroke=0,fill=1)
        p(label,54,y-9,size=8,bold=True,color=TEAL)
        p(f'<link href="{url}" color="{TEAL}"><u>{escape(url)}</u></link>',54,y-27,size=10,bold=True)
        y -= 62
    y=p(f'Apresentação: <b>{duracao}</b>, não listada. Acesso sem autenticação e duração conferidos no YouTube; '
        'participação dos dois em fala e câmera confirmada pelo grupo.',43,y-1)-16
    y=p('Itens disponíveis no repositório',43,y,size=12,bold=True)-8
    rows=[
        ['1. Notebooks','01, 02 e 03 concluídos e executados. EDA: seis gráficos de cinco tipos, antes/depois e painel final.'],
        ['2. Consultas SQL','sql/consultas.sql: oito consultas comentadas, VIEW final e conferência com Pandas.'],
        ['3. Banco SQLite','dados/projeto.db (42,96 MB), reconstruído pelo notebook 02.'],
        ['4. Dicionário e fluxo','docs/dicionario_dados.md; docs/fluxo_etl.md; diagrama em PDF e PNG.'],
        ['5. Resumo executivo','docs/resumo_executivo.pdf: uma página, Big Idea, dois gráficos, recomendações e limites.'],
        ['6. Slides','docs/pitch_slides.pdf: oito slides de apoio ao pitch.'],
        ['7. Vídeo','Link acima e no README. Duração dentro dos 5 a 7 minutos exigidos.'],
        ['8. README final','Tema, integrantes, fontes públicas com links, execução do projeto e link da apresentação.'],
    ]
    table=Table([[Paragraph(a,body),Paragraph(b,body)] for a,b in rows],colWidths=[112,w-198])
    table.setStyle(TableStyle([('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,colors.HexColor('#EFF5F9')]),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    _,height=table.wrap(w-86,10000)
    table.drawOn(c,43,y-height)
    y -= height+15
    y=p('<b>Big Idea:</b> na amostra brasileira de 2025, a média salarial fica 40,0% acima da mediana. '
        'Use medianas com contexto de país e modalidade para orientar referências de carreira em TI.',43,y)-8
    y=p('<b>Validação:</b> três notebooks sem erro; dados reais e públicos; gráficos com eixos, unidades e fontes. '
        '<b>Limites:</b> amostra voluntária, salários autodeclarados e associações sem prova causal.',43,y)-8
    p('<b>Conferência do histórico:</b> o commit existente de Nícolas não altera arquivos; '
        'uma contribuição efetiva ainda precisa ser registrada pela própria conta.',43,y,size=8)
    p('No campo de texto do AVA, informar também os links do repositório e do vídeo acima.',43,30,size=8,color=TEAL)
    c.save()
    texto=('Entrega final — Grupo 11 | Data Science\n'
        'Tema: Mercado de trabalho em TI\n\n'
        'Eduardo Fernandes Habib Vieira — RA 2310935\n'
        'Nícolas Amaral de Almeida — RA 2310794\n\n'
        f'Repositório: {REPO}\nVídeo do pitch ({duracao}): {video}\n\n'
        'O repositório contém os três notebooks concluídos, oito consultas SQL, banco SQLite, '
        'dicionário e diagrama do pipeline, gráficos com antes/depois e painel final, '
        'resumo executivo de uma página, slides do pitch e README com fontes e instruções de execução.\n')
    (ROOT/'docs/texto_para_ava.txt').write_text(texto,encoding='utf-8')
    print('Documento do AVA gerado: uma página, com links clicáveis do GitHub e do vídeo.')


if __name__ == '__main__':
    main()
