import os

def calcular_indicadores_inttegra(area_ha, peso_ganho_total_kg, receita_bruta, custos_operacionais_efetivos, custos_nao_desembolsaveis, valor_rebanho_inicio, valor_rebanho_fim):
    """
    Calcula os indicadores fundamentais de gestão inspirados na Metodologia Inttegra (Antonio Chaker):
    - @ produzida por hectare por ano (@/ha/ano)
    - COE (Custo Operacional Efetivo) e COT (Custo Operacional Total)
    - EBITDA Pecuário e Margem EBITDA (%)
    - Lucro Líquido por Hectare
    """
    if area_ha <= 0:
        area_ha = 1.0
        
    # 1. Arrobas produzidas por hectare
    arrobas_produzidas = (peso_ganho_total_kg * 0.5) / 15.0
    arrobas_por_ha = arrobas_produzidas / area_ha
    
    # 2. Variação de Inventário
    variacao_inventario = valor_rebanho_fim - valor_rebanho_inicio
    receita_ajustada = receita_bruta + variacao_inventario
    
    # 3. COE e COT
    coe_por_ha = custos_operacionais_efetivos / area_ha
    cot_total = custos_operacionais_efetivos + custos_nao_desembolsaveis
    cot_por_ha = cot_total / area_ha
    
    # 4. EBITDA Pecuário (Receita Ajustada - COE)
    ebitda_pecuario = receita_ajustada - custos_operacionais_efetivos
    margem_ebitda = (ebitda_pecuario / receita_ajustada * 100.0) if receita_ajustada > 0 else 0.0
    
    # 5. Lucro Líquido por Hectare
    lucro_liquido_total = receita_ajustada - cot_total
    lucro_por_ha = lucro_liquido_total / area_ha
    
    # Classificação de Desempenho baseada nos benchmarks Inttegra (Top 10% vs Média)
    classificacao = "Média de Mercado"
    if arrobas_por_ha >= 15.0 and margem_ebitda >= 35.0:
        classificacao = "Elite (Padrão Top 10% Inttegra)"
    elif arrobas_por_ha >= 10.0 and margem_ebitda >= 25.0:
        classificacao = "Acima da Média"

    return {
        "arrobas_por_ha": round(arrobas_por_ha, 2),
        "coe_por_ha": round(coe_por_ha, 2),
        "cot_por_ha": round(cot_por_ha, 2),
        "ebitda_pecuario": round(ebitda_pecuario, 2),
        "margem_ebitda": round(margem_ebitda, 1),
        "lucro_por_ha": round(lucro_por_ha, 2),
        "classificacao": classificacao
    }
