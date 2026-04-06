# ==============================================
# Bibliotecas
# ==============================================
from abc import ABC, abstractmethod
import random
from time import time
from datetime import datetime
import sqlite3


# ==============================================
# Classe Banco (SEM conexão global)
# ==============================================
class Banco:
    _conexao = None

    @classmethod
    def conectar(cls):
        if cls._conexao is None:
            return sqlite3.connect("banco.db")

    # ==============================================
    # Criar Tabelas
    # ==============================================
    @classmethod
    def criar_tabelas(cls):
        with cls.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL
            )
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS itens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                tipo TEXT NOT NULL,
                autor TEXT,
                edicao INTEGER,
                disponivel BOOLEAN NOT NULL
            )
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS emprestimos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER,
                item_id INTEGER,
                data_emprestimo TEXT,
                data_devolucao TEXT,
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
                FOREIGN KEY(item_id) REFERENCES itens(id)
            )
            """)


# ==============================================
# Decorador
# ==============================================
def log(func):
    def main(*args, **kwargs):
        ini = time()
        print(f"\n[LOG] Executando: {func.__name__}")
        resultado = func(*args, **kwargs)
        fim = time()
        print(f"[LOG] Finalizado em {fim - ini}s \n")
        return resultado
    return main


# ==============================================
# Item
# ==============================================
class Item(ABC):
    def __init__(self, titulo):
        self.titulo = titulo
        self.__disponivel = True

    def salvar(self, tipo, autor=None, edicao=None):
        with Banco.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO itens (titulo, tipo, autor, edicao, disponivel)
            VALUES (?, ?, ?, ?, ?)
            """, (self.titulo, tipo, autor, edicao, self.disponivel))

            self.id = cursor.lastrowid

    @property
    def disponivel(self):
        return self.__disponivel

    @log
    def emprestar(self):
        if self.disponivel:
            self.__disponivel = False
            return "Empréstimo Realizado"
        return "Item não disponível"

    @log
    def devolver(self):
        self.__disponivel = True
        return "Item devolvido"

    @abstractmethod
    def descricao(self):
        pass


# ==============================================
# Livro
# ==============================================
class Livro(Item):
    def __init__(self, titulo, autor):
        super().__init__(titulo)
        self.autor = autor
        self.salvar("livro", autor=autor)

    def descricao(self):
        return f"Livro: {self.titulo} - {self.autor}"


# ==============================================
# Revista
# ==============================================
class Revista(Item):
    def __init__(self, titulo):
        super().__init__(titulo)
        self.edicao = random.randint(1000, 9999)
        self.salvar("revista", edicao=self.edicao)

    def descricao(self):
        return f"Revista: {self.titulo} - Edição n°{self.edicao}"


# ==============================================
# Usuario
# ==============================================
class Usuario:
    def __init__(self, nome):
        if not nome:
            raise ValueError("Nome obrigatório")

        self.nome = nome
        self._itens = []
        self.salvar()

    def salvar(self):
        with Banco.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO usuarios(nome) VALUES (?)
            """, (self.nome,))

            self.id = cursor.lastrowid

    def pegar_item(self, item: Item):
        if not item.disponivel:
            return "Item não disponível"

        with Banco.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO emprestimos (usuario_id, item_id, data_emprestimo)
            VALUES (?, ?, ?)
            """, (self.id, item.id, datetime.now().isoformat()))

            cursor.execute("""
            UPDATE itens SET disponivel = 0 WHERE id = ?
            """, (item.id,))

        item.emprestar()
        return f"{self.nome} pegou {item.titulo}"

    def devolver_item(self, item: Item):
        with Banco.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            UPDATE emprestimos
            SET data_devolucao = ?
            WHERE item_id = ? AND data_devolucao IS NULL
            """, (datetime.now().isoformat(), item.id))

            cursor.execute("""
            UPDATE itens SET disponivel = 1 WHERE id = ?
            """, (item.id,))

        item.devolver()
        return "Item devolvido"
    
    def listar_itens(self):
        with Banco.conectar() as conn:
            cursor = conn.cursor()

            cursor.execute("""
            SELECT itens.id, itens.titulo
            FROM itens
            JOIN emprestimos ON itens.id = emprestimos.item_id
            WHERE emprestimos.usuario_id = ?
            AND emprestimos.data_devolucao IS NULL
            """, (self.id,))

            dados = cursor.fetchall()

        print(f"Itens com {self.nome}:")

        if not dados:
            print("Nada!!")
        else:
            for i, item in enumerate(dados, start=1):
                print(f"{i} - {item[1]}")


# if __name__ == "__main__":

# indica o contexto em que um módulo está sendo executado. Se o script for executado diretamente, __name__ é igual a '__main__'. Se for importado, __name__ recebe o nome do arquivo.
print(__name__)

Banco.criar_tabelas()

u1 = Usuario("João")
u2 = Usuario("Maria")
u3 = Usuario("Andrea")
u4 = Usuario("Pietro")


l1 = Livro("1984", "George Orwell")
l2 = Livro("O Capital", "Lenin")
l3 = Livro("Harry Potter", "Bruce Willis")

r1 = Revista("Batman - O Caleiro das Trevas")
r2 = Revista("Liga da Justiça")
r3 = Revista("Thor - Ragnarok")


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
