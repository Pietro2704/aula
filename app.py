from flask import Flask, request, jsonify
from classes import Usuario, Livro, Revista, Banco

app = Flask(__name__)
Banco.criar_tabelas()


# =========================
# 👤 USUÁRIOS
# =========================
@app.route("/usuarios")
def listar_usuarios():
    with Banco.conectar() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM usuarios")
        dados = cursor.fetchall()

    return jsonify([
        {"id": u[0], "nome": u[1]}
        for u in dados
    ])


@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    data = request.json
    nome = data.get("nome")

    if not nome:
        return jsonify({"erro": "Nome é obrigatório"}), 400

    try:
        user = Usuario(nome)

        return jsonify({
            "id": user.id,
            "nome": user.nome
        }), 201

    except Exception as e:
        return jsonify({"erro": str(e)}), 400


# =========================
# 📚 ITENS
# =========================
@app.route("/itens")
def listar_itens():
    with Banco.conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM itens")
        dados = cursor.fetchall()

    lista = []
    for it in dados:
        lista.append({
            "id": it[0],
            "titulo": it[1],
            "tipo": it[2],
            "autor": it[3],
            "edicao": it[4],
            "disponivel": bool(it[5])
        })

    return jsonify(lista)


@app.route("/itens", methods=["POST"])
def criar_item():
    data = request.json

    tipo = data.get("tipo")
    titulo = data.get("titulo")

    if not tipo or not titulo:
        return jsonify({"erro": "Tipo e título são obrigatórios"}), 400

    if tipo == "livro":
        autor = data.get("autor")

        if not autor:
            return jsonify({"erro": "Autor é obrigatório para livro"}), 400

        item = Livro(titulo, autor)

    elif tipo == "revista":
        item = Revista(titulo)

    else:
        return jsonify({"erro": "Tipo inválido"}), 400

    return jsonify({
        "id": item.id,
        "titulo": item.titulo
    }), 201


# =========================
# 🚀 RODAR
# =========================
if __name__ == "__main__":
    app.run(debug=True)
