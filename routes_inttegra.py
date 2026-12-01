from flask import Blueprint, render_template, request, jsonify
from inttegra_kpis import calcular_indicadores_inttegra

bp_inttegra = Blueprint('inttegra_kpis', __name__)

@bp_inttegra.route('/gestao/inttegra', methods=['GET', 'POST'])
def dashboard_inttegra_view():
    """Painel de Gestão e KPIs de Alta Performance (Metodologia Inttegra / Antonio Chaker)."""
    resultado = None
    if request.method == 'POST':
        try:
            area = float(request.form.get('area_ha', 250))
            ganho_peso = float(request.form.get('peso_ganho_total', 15000))
            rec_bruta = float(request.form.get('receita_bruta', 180000))
            coe = float(request.form.get('custos_operacionais', 95000))
            cot_nao_des = float(request.form.get('custos_nao_desembolsaveis', 15000))
            reb_ini = float(request.form.get('rebanho_inicio', 300000))
            reb_fim = float(request.form.get('rebanho_fim', 340000))
            
            resultado = calcular_indicadores_inttegra(area, ganho_peso, rec_bruta, coe, cot_nao_des, reb_ini, reb_fim)
        except Exception as e:
            resultado = {"erro": str(e)}
            
    # Dados padrão para exibição inicial se não houver POST
    padrao = calcular_indicadores_inttegra(250, 15000, 180000, 95000, 15000, 300000, 340000)
    return render_template('dashboard_inttegra.html', resultado=resultado or padrao)
