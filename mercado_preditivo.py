import os
import math

def prever_mercado_boi():
    """
    Simula um painel preditivo de preços da arroba do boi gordo e bezerro 
    com base em tendências históricas e projeções estocásticas/séries temporais.
    """
    # Exemplo de dados simulados de cotação atual e projeções de 3, 6 e 12 meses
    cotacao_atual_boi = 315.50  # R$ por `@` (15kg)
    cotacao_atual_bezerro = 2450.00 # R$ cabeça
    
    # Projeção baseada em ciclo pecuário e sazonalidade
    projecoes = {
        "atual": {
            "boi_arroba": cotacao_atual_boi,
            "bezerro": cotacao_atual_bezerro
        },
        "3_meses": {
            "boi_arroba": round(cotacao_atual_boi * 1.034, 2),
            "bezerro": round(cotacao_atual_bezerro * 1.025, 2),
            "tendencia": "Alta moderada (Entressafra)"
        },
        "6_meses": {
            "boi_arroba": round(cotacao_atual_boi * 1.072, 2),
            "bezerro": round(cotacao_atual_bezerro * 1.050, 2),
            "tendencia": "Alta forte (Pico de entressafra)"
        },
        "12_meses": {
            "boi_arroba": round(cotacao_atual_boi * 1.040, 2),
            "bezerro": round(cotacao_atual_bezerro * 1.080, 2),
            "tendencia": "Estabilização / Início de inversão de ciclo"
        }
    }
    return projecoes

def calcular_lucro_projetado(peso_vivo_kg, custo_producao_arroba):
    """
    Cruza o custo de produção atual da fazenda com as projeções de mercado 
    para calcular a margem de lucro projetada para venda.
    """
    arrobas = (peso_vivo_kg * 0.5) / 15.0 # Rendimento de carcaça 50%
    mercado = prever_mercado_boi()
    
    receita_atual = arrobas * mercado["atual"]["boi_arroba"]
    custo_total = arrobas * custo_producao_arroba
    lucro_atual = receita_atual - custo_total
    
    receita_6m = arrobas * mercado["6_meses"]["boi_arroba"]
    lucro_6m = receita_6m - custo_total
    
    return {
        "peso_kg": peso_vivo_kg,
        "arrobas": round(arrobas, 2),
        "custo_producao_arroba": custo_producao_arroba,
        "lucro_venda_hoje": round(lucro_atual, 2),
        "lucro_venda_6_meses": round(lucro_6m, 2),
        "recomendacao": "Aguardar 6 meses (Pico de alta)" if lucro_6m > lucro_atual else "Vender agora"
    }
