from flask import Flask, jsonify, request

app = Flask(__name__)
tarefas = []
proximo_id = 1
@app.route('/')
def home():
    return 'Bem-vindo à API de tarefas!'
@app.route('/tarefas', methods=['GET'])
def listar_tarefas():
    return jsonify(tarefas)
@app.route('/tarefas', methods=['POST'])
def criar_tarefa():
    global proximo_id
    descricao = request.json.get('descricao')
    nova_tarefa = {'id': proximo_id, 'descricao': descricao}
    proximo_id += 1
    tarefas.append(nova_tarefa)
    return jsonify(nova_tarefa), 201
# Implemente as rotas para atualizar e excluir tarefas aqui
@app.route('/tarefas/<int:id>', methods=['GET'])
def obter_por_id(id):
    print(id)
    print(tarefas)
    for tarefa in tarefas:
       print(tarefa["id"])
       if tarefa["id"] == id:
           return jsonify(tarefa)
    
    return jsonify({"status": 404}), 404
@app.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar_tarefa(id):
    descricao = request.json.get("descricao")
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["descricao"] = descricao
            return jsonify(tarefa)
        
    return jsonify({"status": 404}), 404
@app.route('/tarefas/<int:id>', methods=['DELETE'])
def deletar_tarefa(id):
    indice = None
    for i,tarefa in enumerate(tarefas):
        if tarefa["id"] == id:
            indice = i
            break
    
    if indice is None:
        return jsonify({"status": 404}), 404
    
    del tarefas[indice]
    return jsonify({"status": 200}), 200

if __name__ == '__main__':
    app.run(debug=True)