import classes

# indica o contexto em que um módulo está sendo executado. Se o script for executado diretamente, __name__ é igual a '__main__'. Se for importado, __name__ recebe o nome do arquivo.
print(__name__)



classes.Banco.criar_tabelas()

u1 = classes.Usuario("João")
u2 = classes.Usuario("Maria")
u3 = classes.Usuario("Andrea")
u4 = classes.Usuario("Pietro")


l1 = classes.Livro("1984", "George Orwell")
l2 = classes.Livro("O Capital", "Lenin")
l3 = classes.Livro("Harry Potter", "Bruce Willis")

r1 = classes.Revista("Batman - O Caleiro das Trevas")
r2 = classes.Revista("Liga da Justiça")
r3 = classes.Revista("Thor - Ragnarok")


print(u1.pegar_item(l1))
print(u1.pegar_item(r1))

print(u2.pegar_item(l2))
print(u2.pegar_item(l3))

print(u1.devolver_item(l1))
print(u2.devolver_item(l2))

print(u3.pegar_item(l2))
print(u3.pegar_item(r2))

print(u1.devolver_item(r1))
print(u2.devolver_item(l3))
print(u3.devolver_item(l2))

print(u1.pegar_item(r2))
print(u2.pegar_item(l3))
print(u4.pegar_item(r3))


users = [u1, u2, u3, u4]
for user in users:
    user.listar_itens()









import requests

# 🌐 URL base da API (endereço principal)
url = "https://jsonplaceholder.typicode.com"

# 📍 Endpoint (recurso que queremos acessar)
endpoint = "/users"

# 🔗 Montando a URL final da requisição
pedido = url + endpoint

# 📤 Enviando a requisição GET
resposta = requests.get(pedido)

# 🔢 Status da resposta
print("Status code:", resposta.status_code)

# 📦 Convertendo o retorno para JSON (lista de usuários)
users = resposta.json()

# 📊 Quantidade de usuários retornados
print("Quantidade de usuários:", len(users))



























import requests

url = "https://jsonplaceholder.typicode.com"
endpoint = "/users"

pedido = url + endpoint

# 📦 Dados que queremos enviar para a API
novo_usuario = {
    "name": "João Silva",
    "username": "joaosilva",
    "email": "joao@email.com",
    "address": {
      "street": "Rua da Palmeiras",
      "city": "São Paulo"
    }
}

# 📤 Enviando a requisição POST
resposta = requests.post(pedido, json=novo_usuario)

# 🔢 Status da resposta
print("Status code:", resposta.status_code)

# 📥 Dados que a API devolveu
usuario_criado = resposta.json()
print("\nUsuário retornado pela API:")
print(usuario_criado)




# =========================
# GET
# =========================
# import requests

# url = "http://127.0.0.1:5000/usuarios"
# resposta = requests.get(url)

# print("Status:", resposta.status_code)

# dados = resposta.json()
# print(dados)

# # =========================
# # POST usuario
# # =========================
# import requests

# url = "http://127.0.0.1:5000/usuarios"

# novo_usuario = {
#     "nome": "Pietro"
# }

# resposta = requests.post(url, json=novo_usuario)

# print("Status:", resposta.status_code)
# print(resposta.json())


# # =========================
# # POST item
# # =========================
import requests

url = "http://127.0.0.1:5000/itens"

item = {
    "tipo": "livro",
    "titulo": "1984",
    "autor": "George Orwell"
}

resposta = requests.post(url, json=item)

print("Status:", resposta.status_code)
print(resposta.json())