# cert_generator.py
import io
import os
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import Paragraph, Frame

# ================= CONFIGURAÇÃO =================
# Fontes
FONT_REGULAR = os.path.join("montserrat", "Montserrat-Regular.ttf")
FONT_BOLD = os.path.join("montserrat", "Montserrat-ExtraBold.ttf")
FONT_SEMI_BOLD = os.path.join("montserrat","Montserrat-SemiBold.ttf")
FONT_NAME_REGULAR = "Montserrat"
FONT_NAME_BOLD = "Montserrat-Bold"
FONT_NAME_SEMI_BOLD = "Montserrat-SemiBold"

# Cores
COR_TITULO = colors.HexColor("#2d3f62")
COR_CORPO = colors.HexColor("#000000")

# Layout
PAGE_SIZE = landscape(A4)

# Logos do topo
LOGOS = ["logo_ee.png","logo_daee.png", "logo_ufmg.png"]
LARGURA_LOGO = 120
ESCALA_LOGO = 1.5             # escala das logos do topo
ESPACO_LOGOS = 20             # distância horizontal entre logos
ESPACO_TOPO_LOGOS = 60        # distância do topo do documento até o topo das logos
ESPACO_LOGOS_TITULO = 56      # distância do conjunto de logos até o título

# Logo inferior (abaixo da assinatura)
ESCALA_LOGO_INFERIOR = 1.7    # escala da logo abaixo da assinatura
ESPACO_ASSINATURA_LOGO_INFERIOR = 84  # distância da assinatura até logo inferior

# Título
TITULO = "CERTIFICADO"
TITULO_FONT_SIZE = 52
ESPACO_TITULO_CORPO = 20       # distância do título até o corpo do texto

# Corpo do texto
CORPO_FONT_SIZE = 16
CORPO_LEADING = 24
CORPO_MARGEM_ESQ = 140
CORPO_MARGEM_DIR = 140
CORPO_ALTURA_CAIXA = 200
ESPACO_CORPO_ASSINATURA = 12   # distância do final do corpo até a linha da assinatura

# Camada translúcida
CAMADA_OPACIDADE = 0.9

# Assinatura
ASSINATURA_NOME = "TALVANI DE SOUZA BARBOSA"
ASSINATURA_CARGO = "PRESIDENTE DO DA EEUFMG"
ASSINATURA_FONT_SIZE_NOME = 17
ASSINATURA_FONT_SIZE_CARGO = 12.9
ASSINATURA_LINHA_LARGURA = 200

# =================================================

# registra fontes
pdfmetrics.registerFont(TTFont(FONT_NAME_REGULAR, FONT_REGULAR))
pdfmetrics.registerFont(TTFont(FONT_NAME_BOLD, FONT_BOLD))
pdfmetrics.registerFont(TTFont(FONT_NAME_SEMI_BOLD, FONT_SEMI_BOLD))

def gerar_certificado(nome, matricula, curso, atividade, horas, tipo, categoria, opacidade=CAMADA_OPACIDADE):
    buffer = io.BytesIO()
    largura, altura = PAGE_SIZE
    c = canvas.Canvas(buffer, pagesize=PAGE_SIZE)

    # --- Background sem escala, alinhado à direita inferior ---
    background = ImageReader("background.png")
    iw, ih = background.getSize()
    c.drawImage(background, largura - iw, 0, width=iw, height=ih, mask='auto')

    # --- Camada translúcida branca ---
    try:
        c.setFillColorRGB(1, 1, 1)
        c.setFillAlpha(opacidade)
        c.rect(0, 0, largura, altura, fill=1, stroke=0)
        c.setFillAlpha(1)
    except:
        pass

    # --- Logos centralizadas ---
    num_logos = len(LOGOS)
    total_largura_logos = LARGURA_LOGO * ESCALA_LOGO * num_logos + ESPACO_LOGOS * (num_logos - 1)
    x_inicio = (largura - total_largura_logos) / 2
    y_logo_top = altura - ESPACO_TOPO_LOGOS  # topo do documento

    altura_max_logo = 0
    for i, logo in enumerate(LOGOS):
        img = ImageReader(logo)
        iw_logo, ih_logo = img.getSize()
        altura_logo = (ih_logo / iw_logo) * LARGURA_LOGO * ESCALA_LOGO
        x_logo = x_inicio + i * (LARGURA_LOGO * ESCALA_LOGO + ESPACO_LOGOS)
        y_logo = y_logo_top - altura_logo
        c.drawImage(img, x_logo, y_logo, width=LARGURA_LOGO * ESCALA_LOGO, height=altura_logo, mask='auto')
        altura_max_logo = max(altura_max_logo, altura_logo)

    # --- Título abaixo das logos ---
    ALTURA_TITULO = y_logo_top - altura_max_logo - ESPACO_LOGOS_TITULO
    c.setFont(FONT_NAME_BOLD, TITULO_FONT_SIZE)
    c.setFillColor(COR_TITULO)
    c.drawCentredString(largura / 2, ALTURA_TITULO, TITULO)

    # --- Corpo do texto ---
    texto = f"""
    O Diretório Acadêmico da Escola de Engenharia da UFMG declara para os devidos fins que o discente {nome},
    matrícula {matricula}, do curso {curso}, desenvolveu atividade {atividade}, como voluntário com carga horária
    de {horas} horas. Atividade do tipo {tipo}, categoria {categoria}, conforme resolução 02 de 2019 da
    congregação da Escola de Engenharia da UFMG.
    """
    y_topo_corpo = ALTURA_TITULO - CORPO_FONT_SIZE - ESPACO_TITULO_CORPO
    y_frame = y_topo_corpo - CORPO_ALTURA_CAIXA
    largura_caixa = largura - (CORPO_MARGEM_ESQ + CORPO_MARGEM_DIR)

    draw_justified_text(
        c,
        texto,
        CORPO_MARGEM_ESQ,
        y_frame,
        largura_caixa,
        CORPO_ALTURA_CAIXA,
        font_name=FONT_NAME_REGULAR,
        font_size=CORPO_FONT_SIZE,
        leading=CORPO_LEADING,
        color=COR_CORPO
    )

    # --- Assinatura ---
    y_assinatura = y_frame - ESPACO_CORPO_ASSINATURA
    c.setLineWidth(1)
    c.line(largura / 2 - ASSINATURA_LINHA_LARGURA, y_assinatura,
           largura / 2 + ASSINATURA_LINHA_LARGURA, y_assinatura)

    c.setFont(FONT_NAME_SEMI_BOLD, ASSINATURA_FONT_SIZE_NOME)
    c.drawCentredString(largura / 2, y_assinatura - 25, ASSINATURA_NOME)

    c.setFont(FONT_NAME_SEMI_BOLD, ASSINATURA_FONT_SIZE_CARGO)
    c.drawCentredString(largura / 2, y_assinatura - 45, ASSINATURA_CARGO)

    # --- Logo abaixo da assinatura ---
    logo_da = ImageReader("logo_daee.png")
    iw_logo, ih_logo = logo_da.getSize()
    altura_logo = (ih_logo / iw_logo) * LARGURA_LOGO * ESCALA_LOGO_INFERIOR
    y_logo_inferior = y_assinatura - 45 - ESPACO_ASSINATURA_LOGO_INFERIOR
    c.drawImage(logo_da, largura / 2 - (LARGURA_LOGO * ESCALA_LOGO_INFERIOR) / 2, y_logo_inferior,
                width=LARGURA_LOGO * ESCALA_LOGO_INFERIOR, height=altura_logo, mask='auto')

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer


def draw_justified_text(c, texto, x, y, largura_caixa, altura_caixa, font_name="Montserrat", font_size=16, leading=24, color=colors.black):
    """
    Desenha texto justificado usando o framework Platypus do ReportLab.
    """
    styles = getSampleStyleSheet()
    justified_style = ParagraphStyle(
        'Justified',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=font_size,
        leading=leading,
        alignment=TA_JUSTIFY,
        spaceAfter=leading / 2,
        textColor=color
    )

    frame = Frame(
        x, y, largura_caixa, altura_caixa,
        leftPadding=0,
        bottomPadding=0,
        rightPadding=0,
        topPadding=0,
        showBoundary=0
    )

    story = []
    paragrafos = texto.split("\n\n")
    for paragrafo in paragrafos:
        if paragrafo.strip():
            p = Paragraph(paragrafo, justified_style)
            story.append(p)

    frame.addFromList(story, c)
    return y - altura_caixa
