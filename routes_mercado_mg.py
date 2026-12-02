from flask import Blueprint, render_template, request, redirect, url_for, flash
from mercado_preditivo_mg import carregar_precos_regiao, salvar_precos_regiao
from mercado_preditivo import calcular_lucro_projetado

bp_mercado_mg = Blueprint('mercado_mg', __name__)

@bp_mercado_mg.route('/mercado/preditivo', methods=['GET', 'POST'])
def mercado_preditivo_mg_view():
    """Painel Preditivo de Mercado atualizado para o Triângulo Mineiro com categorias completas."""
    if request.method == 'POST':
        try:
            novos = {
                "regiao": request.form.get("regiao", "Triângulo Mineiro"),
                "boi_gordo": float(request.form.get("boi_gordo", 315.5)),
                "novilha": float(request.form.get("novilha", 302.0)),
                "vaca_gorda": float(request.form.get("vaca_gorda", 290.0)),
                "bezerro": float(request.form.get("bezerro", 2450.0))
            }
            salvar_precos_regiao(novos)
            flash("Cotações regionais atualizadas com sucesso!", "success")
            return redirect(url_for('mercado_mg.mercado_preditivo_mg_view'))
        except Exception as e:
            flash(f"Erro ao atualizar cotações: {e}", "error")

    precos = carregar_precos_regiao()
    
    # Projeção de 3, 6 e 12 meses baseada nos preços da praça regional
    boi = precos["boi_gordo"]
    projecoes = {
        "atual": precos,
        "3_meses": {
            "boi_gordo": round(boi * 1.034, 2),
            "novilha": round(precos["novilha"] * 1.03, 2),
            "vaca_gorda": round(precos["vaca_gorda"] * 1.03, 2),
            "bezerro": round(precos["bezerro"] * 1.025, 2),
            "tendencia": "Alta moderada (Entressafra)"
        },
        "6_meses": {
            "boi_gordo": round(boi * 1.072, 2),
            "novilha": round(precos["novilha"] * 1.06, 2),
            "vaca_gorda": round(precos["vaca_gorda"] * 1.05, 2),
            "bezerro": round(precos["bezerro"] * 1.05, 2),
            "tendencia": "Pico de entressafra"
        }
    }
    
    simulacao = calcular_lucro_projetado(450.0, 220.0)
    return render_template('mercado_preditivo_mg.html', precos=precos, projecoes=projecoes, simulacao=simulacao)
