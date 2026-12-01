import os

def calcular_ponto_equilibrio(peso_inicial_kg, peso_atual_kg, custo_aquisicao_rs, custo_diario_por_cabeca, dias_confinamento, arroba_venda_estimada):
    """
    Calcula o Ponto de Equilíbrio (Breakeven) e a margem de lucro por cabeça/lote 
    seguindo os padrões analíticos do JetBov.
    """
    ganho_peso = peso_atual_kg - peso_inicial_kg
    custo_total_operacional = custo_diario_por_cabeca * dias_confinamento
    custo_total_producao = custo_aquisicao_rs + custo_total_operacional
    
    # Arrobas produzidas e finais (rendimento carcaça 50%)
    arrobas_finais = (peso_atual_kg * 0.5) / 15.0
    
    # Preço mínimo de venda por arroba para não ter prejuízo (Breakeven)
    preco_minimo_arroba = custo_total_producao / arrobas_finais if arrobas_finais > 0 else 0
    
    receita_projetada = arrobas_finais * arroba_venda_estimada
    lucro_liquido = receita_projetada - custo_total_producao
    margem_percentual = (lucro_liquido / custo_total_producao) * 100 if custo_total_producao > 0 else 0
    
    return {
        "peso_atual": peso_atual_kg,
        "ganho_peso": ganho_peso,
        "custo_total": round(custo_total_producao, 2),
        "arrobas_finais": round(arrobas_finais, 2),
        "breakeven_arroba": round(preco_minimo_arroba, 2),
        "lucro_liquido": round(lucro_liquido, 2),
        "margem_percentual": round(margem_percentual, 2)
    }
