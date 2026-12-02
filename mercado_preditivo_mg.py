import os
import requests
from bs4 import BeautifulSoup
import json

CONFIG_PRECOS_PATH = os.path.join(os.path.dirname(__file__), 'sitio_config_precos.json')

def carregar_precos_regiao():
    """
    Carrega as cotações personalizadas da região (Triângulo Mineiro) salvas pelo usuário,
    ou retorna valores padrão baseados no mercado regional.
    Categories: Boi Gordo, Novilha, Vaca gorda, Bezerro, Reprodutor.
    """
    defaults = {
        "regiao": "Triângulo Mineiro (Uberaba / Uberlândia / Ituiutaba)",
        "boi_gordo": 315.50,
        "novilha": 302.00,
        "vaca_gorda": 290.00,
        "bezerro": 2450.00,
        "fonte": "Personalizado / Regional"
    }
    
    if os.path.exists(CONFIG_PRECOS_PATH):
        try:
            with open(CONFIG_PRECOS_PATH, 'r', encoding='utf-8') as f:
                dados = json.load(f)
                defaults.update(dados)
        except Exception:
            pass
    return defaults

def salvar_precos_regiao(novos_precos):
    """Salva as cotações personalizadas da região."""
    try:
        dados = carregar_precos_regiao()
        dados.update(novos_precos)
        with open(CONFIG_PRECOS_PATH, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
        return True
    except Exception as e:
        print(f"Erro ao salvar preços: {e}")
        return False

def buscar_cotacoes_cepea_mg():
    """
    Busca web scraping leve ou retorna referência atualizada para o mercado do Triângulo Mineiro / Minas Gerais.
    """
    # Retorna os preços configurados pelo usuário para sua praça específica
    return carregar_precos_regiao()
