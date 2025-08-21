# config.py
from dataclasses import dataclass
from reportlab.lib import colors

@dataclass
class CertConfig:
    # Cores
    cor_titulo: colors.Color = colors.HexColor("#2d3f62")
    cor_corpo: colors.Color = colors.HexColor("#000000")

    # Fontes / Tamanhos
    titulo_font_size: int = 52
    corpo_font_size: int = 16
    corpo_leading: int = 24

    # Layout / Espaçamentos
    espaco_topo_logos: int = 60
    espaco_logos_titulo: int = 20
    espaco_titulo_corpo: int = 10
    espaco_corpo_assinatura: int = 50
    espaco_assinatura_logo_inferior: int = 60

    # Logos
    escala_logo: float = 1.5
    largura_logo: int = 120
    espaco_logos: int = 20
    logos: list = ("logo_ee.png", "logo_daee.png", "logo_ufmg.png")

    # Camada branca
    camada_opacidade: float = 0.9
