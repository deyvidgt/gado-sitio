import os

def calcular_resumo_tanque(lista_coletas):
    """
    Calcula o resumo consolidado do tanque de leite (Expedição Diária),
    incluindo volume total, média ponderada de CCS, CPP e projeção de qualidade
    frente aos limites exigidos por laticínios (ex: CCS < 400.000, CPP < 100.000).
    """
    if not lista_coletas:
        return {
            "total_litros": 0.0,
            "media_ccs": 0,
            "media_cpp": 0,
            "status_qualidade": "Sem dados",
            "alerta": "Nenhuma coleta registrada para o período."
        }
        
    total_litros = sum(c.get("litros", 0.0) for c in lista_coletas)
    
    # Média ponderada por litro para CCS e CPP
    soma_ccs_ponderada = sum(c.get("litros", 0) * c.get("ccs", 0) for c in lista_coletas)
    soma_cpp_ponderada = sum(c.get("litros", 0) * c.get("cpp", 0) for c in lista_coletas)
    
    media_ccs = int(soma_ccs_ponderada / total_litros) if total_litros > 0 else 0
    media_cpp = int(soma_cpp_ponderada / total_litros) if total_litros > 0 else 0
    
    # Avaliação de qualidade padrão Normas IN 76/77 MAPA
    status = "Excelente"
    alerta = "Leite dentro dos padrões ideais para bonificação."
    
    if media_ccs > 400000 or media_cpp > 100000:
        status = "Atenção"
        alerta = "Índices acima do limite ideal. Risco de perda de bônus no laticínio."
    if media_ccs > 500000 or media_cpp > 300000:
        status = "Crítico"
        alerta = "Qualidade comprometida! Possível foco de mastite ou falha de higienização."

    return {
        "total_litros": round(total_litros, 2),
        "media_ccs": media_ccs,
        "media_cpp": media_cpp,
        "status_qualidade": status,
        "alerta": alerta
    }
