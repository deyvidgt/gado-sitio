from flask import Blueprint, render_template, request, jsonify
from mercado_preditivo import prever_mercado_boi, calcular_lucro_projetado
from visao_escore import estimar_escore_corporal_por_imagem
import os

bp_avancado_af = Blueprint('avancado_af', __name__)

@bp_avancado_af.route('/curral/bluetooth-rfid', methods=['GET'])
def curral_bluetooth():
    """Página de integração com leitor RFID via Web Bluetooth no curral."""
    return render_template('curral_bluetooth.html')

@bp_avancado_af.route('/mercado/preditivo', methods=['GET'])
def mercado_preditivo_view():
    """Painel de cotações e predição de mercado (Opção E)."""
    mercado = prever_mercado_boi()
    # Simula cálculo para um animal de 450kg com custo de R$ 220 por arroba
    simulacao = calcular_lucro_projetado(450.0, 220.0)
    return render_template('mercado_preditivo.html', mercado=mercado, simulacao=simulacao)

@bp_avancado_af.route('/api/escore-foto', methods=['POST'])
def api_escore_foto():
    """API para processar imagem e estimar escore corporal (Opção F)."""
    if 'foto' not in request.files:
        return jsonify({"erro": "Nenhuma imagem enviada"}), 400
    
    file = request.files['foto']
    if file.filename == '':
        return jsonify({"erro": "Nome do arquivo vazio"}), 400
        
    upload_folder = os.path.join('static', 'uploads_escore')
    os.makedirs(upload_folder, exist_ok=True)
    filepath = os.path.join(upload_folder, file.filename)
    file.save(filepath)
    
    resultado = estimar_escore_corporal_por_imagem(filepath)
    return jsonify(resultado)
