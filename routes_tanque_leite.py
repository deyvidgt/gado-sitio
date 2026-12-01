from flask import Blueprint, render_template, request, jsonify
from tanque_leite import calcular_resumo_tanque

bp_tanque = Blueprint('tanque_leite', __name__)

@bp_tanque.route('/leite/tanque', methods=['GET', 'POST'])
def painel_tanque_view():
    """Painel de Expedição e Qualidade do Tanque de Leite (Inspirado no LeiGado)."""
    # Dados de exemplo / simulação para demonstração imediata
    coletas_exemplo = [
        {"data": "2026-12-01", "lote": "Lote 1 - Vacas em Lactação", "litros": 450.5, "ccs": 210000, "cpp": 45000},
        {"data": "2026-12-01", "lote": "Lote 2 - Alta Produção", "litros": 680.0, "ccs": 180000, "cpp": 38000},
        {"data": "2026-11-30", "lote": "Geral", "litros": 1100.0, "ccs": 195000, "cpp": 41000}
    ]
    
    resumo = calcular_resumo_tanque(coletas_exemplo)
    return render_template('tanque_leite.html', resumo=resumo, coletas=coletas_exemplo)
