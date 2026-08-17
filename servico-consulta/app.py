import os
import re
from flask import Flask, jsonify

app = Flask(__name__)
PORT = int(os.getenv("PORT", 3000))

# BANCO DE DADOS LOCAL (MOCK) PARA SIMULAR A API EXTERNA SEM DEPENDER DE REDE
CEPS_SIMULADOS = {
    "01001000": {
        "cep": "01001-000",
        "logradouro": "Praça da Sé",
        "bairro": "Sé",
        "localidade": "São Paulo",
        "uf": "SP"
    },
    "13203000": {
        "cep": "13203-000",
        "logradouro": "Avenida Jundiaí",
        "bairro": "Anhangabaú",
        "localidade": "Jundiaí",
        "uf": "SP"
    }
}

@app.route('/cep/<string:numero>', methods=['GET'])
def consultar_cep(numero):
    # 1. Validação de formato (Erro de Cliente)
    cep_limpo = re.sub(r'\D', '', numero)
    if len(cep_limpo) != 8:
        return jsonify({"erro": "Requisição inválida. O CEP deve conter exatamente 8 dígitos numéricos."}), 400

    # 2. Simulação da Chamada à API Externa Resiliente
    # Se o CEP existir no nosso banco simulado, retorna o Sucesso (200)
    if cep_limpo in CEPS_SIMULADOS:
        dados_api = CEPS_SIMULADOS[cep_limpo]
        return jsonify({
            "sucesso": True,
            "dados": {
                "cep": dados_api.get("cep"),
                "logradouro": dados_api.get("logradouro"),
                "bairro": dados_api.get("bairro"),
                "cidade": dados_api.get("localidade"),
                "uf": dados_api.get("uf")
            }
        }), 200
    
    # 3. Verificação de Regra de Negócio (Recurso Inexistente - 404)
    # Se tiver 8 dígitos mas não for nenhum dos cadastrados, simula o erro da base dos Correios
    else:
        return jsonify({"erro": "CEP não localizado na base de dados externa."}), 404

if __name__ == '__main__':
    app.run(port=PORT, debug=True)
