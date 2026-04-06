## 📘 Sistema de Biblioteca Orientado a Objetos

Uma empresa de tecnologia foi contratada para desenvolver parte de um **sistema de biblioteca digital.**

Nesse sistema existem diferentes tipos de itens, como
- Livros
- Revistas

Apesar de serem itens diferentes, todos compartilham algumas características em comum:
- título
- disponibilidade (se está emprestado ou não)
- possibilidade de ser emprestado
- possibilidade de ser devolvido

No entanto, **cada tipo de item possui regras específicas**.

Por exemplo:
- Um **Livro** possui um autor.
- Uma **Revista** possui número de edição.

Além disso, o sistema deve permitir que usuários realizem empréstimos.

Para organizar esse sistema de forma correta e evitar repetição de código, foi decidido utilizar **Programação Orientada a Objetos**, aplicando os conceitos de:
- Abstração
- Herança
- Encapsulamento
- Polimorfismo

Também serão utilizados:
- Decoradores
- @property
- Métodos especiais (__str__)

##### 🎯 **Objetivo do desafio**
Você deverá desenvolver um sistema de biblioteca utilizando classes.

O sistema deverá possuir:

**1️⃣ Uma classe abstrata chamada** `ItemBiblioteca`

Essa classe representará o **modelo geral de um item da biblioteca.**

Ela deverá possuir:

Atributos:
- título
- disponibilidade (privado)

Métodos:
- `emprestar()`
- `devolver()`
- `descricao() (método abstrato)`

Cada tipo de item terá sua própria descrição.

```python
from abc import ABC, abstractmethod

class ItemBiblioteca(ABC):
    def __init__(self, titulo):
        self._titulo = titulo
        self.__disponivel = True

    @abstractmethod
    def descricao(self):
        pass

    def emprestar(self):
        if not self.__disponivel:
            return "Item já emprestado"
        self.__disponivel = False
        return "Empréstimo realizado"

    def devolver(self):
        self.__disponivel = True
        return "Item devolvido"

    @property
    def disponivel(self):
        return self.__disponivel
```

##### **2️⃣ Uma classe Livro**
Essa classe deve herdar de `ItemBiblioteca`.

Regras:
- possui autor
- deve implementar o método `descricao()`

```python
class Livro(ItemBiblioteca):

    def __init__(self, titulo, autor):
        super().__init__(titulo)
        self.autor = autor

    def descricao(self):
        return f"Livro: {self._titulo} - {self.autor}"

    def __str__(self):
        return f"{self._titulo} (Livro)"
```

##### **3️⃣ Uma classe Revista**
Essa classe também deve herdar de `ItemBiblioteca`.

Regras:
- possui número da edição
- deve implementar o método `descricao()`

```python
class Revista(ItemBiblioteca):

    def __init__(self, titulo, edicao):
        super().__init__(titulo)
        self.edicao = edicao

    def descricao(self):
        return f"Revista: {self._titulo} - Edição {self.edicao}"

    def __str__(self):
        return f"{self._titulo} (Revista)"
```

##### **4️⃣ Criar um decorador de log**
Crie um decorador que:
- mostre quando um método começa
- mostre quando termina

Esse decorador será utilizado em operações como empréstimo.

```python
def log_operacao(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] Executando: {func.__name__}")
        resultado = func(*args, **kwargs)
        print(f"[LOG] Finalizado")
        return resultado
    return wrapper
```

##### **6️⃣ Criar uma classe Usuario**
Essa classe representará quem utiliza a biblioteca.

Ela deverá possuir:

Atributos:
- nome
- lista de itens emprestados

Métodos:
- `pegar_item(item)`
- `devolver_item(item)`

Regras:
- só pode pegar itens disponíveis
- ao devolver, o item volta a ficar disponível

```python
class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self._itens = []

    def pegar_item(self, item):
        if item.disponivel:
            item.emprestar()
            self._itens.append(item)
            return "Item emprestado"
        return "Item indisponível"

    def devolver_item(self, item):
        if item in self._itens:
            item.devolver()
            self._itens.remove(item)
            return "Item devolvido"
        return "Item não pertence ao usuário"
```

#### 💥 Desafio extra
Implemente um método:

``listar_itens_usuario()``

Que mostra **todos os itens que o usuário pegou emprestado**.

### 🚀 Próximo passo
Nosso sistema funciona muito bem…

Mas existe um problema:

❌ Quando o programa é encerrado, todos os dados são perdidos

👉 Tudo que criamos some

## 🤔 Como resolver isso?
Precisamos de uma forma de **guardar os dados fora do programa**

Ou seja:
- salvar usuários
- salvar itens
- salvar empréstimos

## 💾 É aqui que entra o banco de dados
Vamos usar o **SQLite** para:
- salvar os itens da biblioteca
- salvar os usuários
- registrar empréstimos

👉 Transformando nosso sistema em algo persistente e real

# 🧠 O que é o SQLite?
Antes de sair usando, vamos entender de forma simples:

> SQLite é como um “arquivo inteligente” que guarda dados

## 🧸 Explicando de forma simples
Imagina isso:
- uma lista em Python guarda dados temporariamente
- um arquivo `.db` guarda dados permanentemente

👉 Mesmo que o programa feche, os dados continuam lá

## ⚙️ Por que usar SQLite?
- não precisa instalar nada
- já vem com o Python
- é leve e rápido
- perfeito para aprendizado e projetos reais

## 📁 Onde os dados ficam?
Quando usamos SQLite, ele cria um arquivo e esse arquivo é o nosso banco de dados

## 🧪 Como funciona na prática?
Vamos começar do zero 👇

```python
# Importar Módulo
import sqlite3
```

> 👉 Esse é o módulo que permite o Python conversar com o banco

```Python
# Estabelecer Conexão e Criar Arquivo
conexao = sqlite3.connect("meu_banco.db")
```

> 👉 Aqui acontece algo importante:
> - se o arquivo **NÃO** existir → ele cria
> - se já existir → ele conecta

💥 Ou seja: aqui nasce o banco

```python
# Criar um cursor
cursor = conexao.cursor()
```

**🧠 O que é o cursor?**

Pensa assim:
> O banco é o "caderno" 📓  
> O cursor é a "caneta" ✏️  

👉 É ele que executa os comandos

Sem cursor, você não consegue fazer nada no banco


## 🛠️ Executando comandos
Agora que temos:
- conexão ✅
- cursor ✅

Podemos começar a trabalhar com o banco

### 📦 Criando nossa primeira tabela
```python
cursor.execute("""
  CREATE TABLE usuarios (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nome TEXT
  )
""")
```

### 🧠 O que está acontecendo aqui?
Criamos uma tabela chamada `usuarios`

Ela tem:
- `id` → número único (gerado automaticamente)
- `nome` → texto

👉 Pense na tabela como uma planilha:

| id | nome |
|----|------|
| 1  | .... |
| 2  | .... |
| 3  | .... |
| 4  | .... |
| 5  | .... |
| 6  | .... |
| 7  | .... |
| 8  | .... |

> 💥 Agora sim temos um lugar para guardar dados

### ⚠️ Importante
Nada é salvo ainda!

Precisamos confirmar com:
```python
conexao.commit()
```

👉 O `commit()` salva as alterações no banco

Sem isso, nada é persistido

## 📥 Inserindo dados no banco (CREATE)
Agora que temos uma tabela, precisamos **colocar dados **dentro dela.

**🧪 Exemplo:**

```python
cursor.execute("""
  INSERT INTO usuarios (nome)
  VALUES ("João")
""")

conexao.commit()
```

### 🧠 O que aconteceu?
👉 Inserimos um novo usuário na tabela

| id |  nome  |
|----|--------|
| 1  | Pietro |

**⚠️ Problema importante:** 
E se o nome vier do usuário?

**❌ Errado (perigoso):**
```python
nome = input("Digite seu nome: ")
cursor.execute(f'INSERT INTO usuarios (nome) VALUES ("{nome}")')
```

> 👉 Isso abre brecha para **SQL Injection**

### SQL Injection (SQLi) 

é uma **vulnerabilidade de segurança** onde um **atacante injeta código SQL malicioso** em uma consulta SQL através de dados não sanitizados fornecidos pelo usuário. **Isso permite que o atacante:**

- Leia dados sensíveis (senhas, cartões de crédito)
- Modifique ou delete dados
- Controle o banco de dados completamente
- Execute comandos do sistema operacional

```python
# Ataque na nossa Query
nome = "Maria'); DROP TABLE usuarios; --"
cursor.execute(f'INSERT INTO usuarios (nome) VALUES ("{nome}")')
```

**SQL Gerado:**
```sql
INSERT INTO usuarios (nome) VALUES ("Maria'); DROP TABLE usuarios; --")
```

Resultado:
- Insere "Maria"
- DELETA toda a tabela usuarios
- O ``--`` comenta o resto da query

**✅ Forma correta (parametrizada)**
```python
nome = input("Digite seu nome: ")

cursor.execute("""
  INSERT INTO usuarios (nome)
  VALUES (?)
""", (nome,))

conexao.commit()
```

> 👉 O ``?`` protege a query

## 📤 Buscando dados (READ)
Agora vamos **ler o que está salvo.**

```python
cursor.execute("SELECT * FROM usuarios")
dados = cursor.fetchall()

print(dados)

# Percorrer os dados
for u in dados:
    print(u)
```

## 🔄 Atualizando dados (UPDATE)
Agora vamos **atualizar o que já está salvo**

```python
cursor.execute("""
  UPDATE usuarios
  SET nome = ?
  WHERE id = ?
""", ("João Silva", 1))

conexao.commit()
```

## ❌ Deletando dados (DELETE)
Também podemos deletar um dado em específico

```python
cursor.execute("""
  DELETE FROM usuarios
  WHERE id = ?
""", (1,))

conexao.commit()
```

## 🔥 Conectando com o sistema
👉 Agora vamos integrar com a classe ``Usuario``

**💡 Ideia didática**

Antes:
```python
usuario = Usuario("João")
```

Agora:
> 👉 Criar usuário E salvar no banco
```python
usuario = Usuario("Carlos")
usuario.salvar(cursor, conexao)
```

**🧩 Exemplo simples de integração**

```python
class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self._itens = []

    def salvar(self, cursor, conexao):
        cursor.execute("""
        INSERT INTO usuarios (nome)
        VALUES (?)
        """, (self.nome,))
        
        conexao.commit()
```

- 👉 Antes: objeto só existia na memória
- 👉 Agora: objeto existe no banco

> 💥 Isso é a base de sistemas reais

**❌ Problema real**

Cada vez que queremos acessar o banco:
- precisamos da conexão
- precisamos do cursor
- precisamos passar isso pra todo lugar

Mas e se tivermos várias partes do sistema usando o banco?
- usuários
- livros
- empréstimos

> 👉 Vamos ficar passando cursor e conexao pra tudo?
> 
> 💥 Isso vira bagunça MUITO rápido

**🎯 Objetivo**

👉 Precisamos de:
- um único ponto de acesso ao banco
- uma forma de acessar isso sem criar objeto toda hora

**🚨 Tentativa comum (que NÃO resolve bem)**

```python
import sqlite3

class Banco:
    def __init__(self):
        self._conexao = None
        self._cursor = None

    def conectar(self):
        if self._conexao is None:
            self._conexao = sqlite3.connect("meu_banco.db")
            self._cursor = self._conexao.cursor()
        return self._cursor

    def commit(self):
        if self._conexao:
            self._conexao.commit()
```

Uso:

```python
banco = Banco()
cursor = banco.conectar()

cursor.execute("""
INSERT INTO usuarios (nome)
VALUES (?)
""", ("João",))

banco.commit()
```

**🤔 Pergunta**

> “Se queremos um banco único… faz sentido criar um objeto?”
> 👉 resposta: **não**

Se **existe apenas uma conexão**, não faz sentido criar múltiplos objetos.


Imagine:
```python
banco1 = Banco()
banco2 = Banco()
banco3 = Banco()
```
Estamos criando vários objetos, mas todos representam:

- 👉 o **mesmo banco**
- 👉 a **mesma conexão**
- 👉 o **mesmo recurso**

Ou seja:

- os objetos não têm estado próprio
- não representam entidades diferentes
- não possuem comportamento individual

Estamos criando objetos **sem necessidade.**

**💡 Primeira melhoria estrutural**

Se queremos uma conexão única, podemos mover os atributos para a classe
e remover o ``__init__``:

```python
class Banco:
    _conexao = None
    _cursor = None

    def conectar(self):
        if self._conexao is None:
            self._conexao = sqlite3.connect("meu_banco.db")
            self._cursor = self._conexao.cursor()
        return self._cursor

    def commit(self):
        if self._conexao:
            self._conexao.commit()
```
Agora:

- a conexão é única
- o cursor é único
- todos os objetos compartilham os mesmos recursos


**⚠️ Mas ainda temos uma inconsistência**

Mesmo sem ``__init__``, ainda estamos criando objetos:

```python
banco = Banco()
cursor = banco.conectar()
```

Mas pense:

- não temos estado no objeto
- não usamos atributos de instância
- não precisamos de múltiplos objetos

Então…

> Por que ainda estamos criando objetos?

**💡 Nova melhoria estrutural**

Se o banco é único, poderíamos simplesmente chamar direto da classe:

Em vez de:

```python
banco = Banco()
banco.conectar()
```

Poderíamos ter:

```python
Banco.conectar()
```

Isso seria:

- mais simples
- mais claro
- mais coerente com a arquitetura

Mas existe um problema…

**⚠️ Limitação atual**

Nossos métodos foram definidos assim:

```python
def conectar(self):
```

Ou seja, eles dependem de um **objeto (self)**.

Isso significa que não conseguimos chamar:

```python
Banco.conectar()
```

Porque não existe ``self``.

Precisamos de métodos que:

- não dependam de instância
- pertençam à classe
- possam ser chamados diretamente


### 💡 Introdução ao ``@classmethod``
📌 O que é um classmethod?

Um ``@classmethod`` é um método que:

- 👉 não pertence ao objeto (self)
- 👉 pertence à classe (cls)
- 👉 pode ser chamado sem criar instância

**❌ Exemplo: Método Normal:**

```python
class Exemplo:

    def metodo(self):
        print("objeto")
```

Uso: 

```python
obj = Exemplo()
obj.metodo()
```

**✅ Exemplo: Classmethod:**

```python
class Exemplo:

    @classmethod
    def metodo(cls):
        print("classe")
```

Uso:

```python
Exemplo.metodo()
```

> “Queremos UM banco no sistema inteiro”

👉 Então:
- não faz sentido usar self
- faz sentido usar cls

### 🔥 Implementação correta
```python
import sqlite3

class Banco:
    _conexao = None
    _cursor = None

    @classmethod
    def conectar(cls):
        if cls._conexao is None:
            cls._conexao = sqlite3.connect("meu_banco.db")
            cls._cursor = cls._conexao.cursor()
        return cls._cursor

    @classmethod
    def commit(cls):
        if cls._conexao:
            cls._conexao.commit()
```

**🧠 O que está acontecendo aqui?**
- 👉 _conexao pertence à classe (compartilhado)
- 👉 só cria conexão uma vez
- 👉 todo mundo usa o mesmo banco


**🧪 Uso (muito mais simples)**
```python
cursor = Banco.conectar()

cursor.execute("""
INSERT INTO usuarios (nome)
VALUES (?)
""", ("Maria",))

Banco.commit()
```

**💥 O que resolvemos?**
- ✅ apenas uma conexão
- ✅ acesso global
- ✅ código mais limpo
- ✅ comportamento previsível

> “Se o recurso precisa ser único, ele não deve nascer de objetos…
> ele deve viver na própria classe.”

**🎯 Objetivo**

👉 Queremos garantir que:

- sempre que um usuário for criado
- ele já seja salvo automaticamente

**💡 Ideia**

👉 O próprio objeto cuida do seu salvamento


### 🔥 Primeira versão (simples e didática)
```python
class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self._itens = []
        self.salvar()

    def salvar(self):
        cursor = Banco.conectar()
        
        cursor.execute("""
        INSERT INTO usuarios (nome)
        VALUES (?)
        """, (self.nome,))
        
        Banco.commit()
```

> “Agora o construtor (__init__) não só cria o objeto…
> ele também salva no banco”


#### 🧠 Problema dessa abordagem
Imagine:

```python
usuario = Usuario("")
```
> 👉 já vai salvar no banco 😬

**💡 Melhoria simples (validação)**

```python
class Usuario:
    def __init__(self, nome):
        if not nome:
            raise ValueError("Nome não pode ser vazio")
        
        self.nome = nome
        self._itens = []
        self.salvar()

    def salvar(self):
        cursor = Banco.conectar()
        
        cursor.execute("""
        INSERT INTO usuarios (nome)
        VALUES (?)
        """, (self.nome,))
        
        Banco.commit()
```


### Integrando com o Sistema de Biblioteca
Agora que aprendemos Banco de Dados e como integrar em uma classe, vamos completar nosso sistema de biblioteca:

#### 🧠 Modelando o Banco

Vamos pensar:
---
- ``**Usuário**``

O que precisamos salvar?
- id
- nome

Tabela:
```
usuarios
---------
id
nome
```
---
- ``**Itens**``

Os itens podem ser:

- Livros
- Revistas

Mas todos compartilham:

- título
- disponibilidade

Então criamos:
```
itens
---------
id
titulo
tipo
autor
edicao
disponivel
```
---

**🧠 Agora o Mais Importante:**

> Como saber qual usuário pegou qual item?

Não podemos colocar isso:

- dentro de usuário
- dentro de item

Porque:

- Um usuário pode pegar vários itens
- Um item pode ser pego várias vezes

Isso é chamado de:

**👉 Relacionamento muitos para muitos**

Então criamos uma tabela intermediária:
```
emprestimos
```

**🧠 Tabela Emprestimos**
```
emprestimos
---------
id
usuario_id
item_id
data_emprestimo
data_devolucao
```



```python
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



if __name__ == "__main__":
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
```

# 🚀 Parte Final — API

## 🤖 O que é uma API?
API significa **Application Programming Interface**
(Interface de Programação de Aplicações)

Uma API é um **meio de comunicação entre sistemas.**

Ela permite que um programa:
- peça dados 📥
- envie dados 📤
- execute ações ⚙️

em outro sistema, sem precisar saber **como ele funciona por dentro**.

👉 A API é um **intermediário**.

### 📚 Analogia com a Biblioteca

- 👤 Usuário → quem faz a ação
- 🧑‍💼 Bibliotecário → API
- 🗄️ Sistema/Banco → onde tudo acontece

**🔄 Funcionamento**

1. O usuário chega e fala:
    - 👉 “Quero pegar o livro 1984”

2. O bibliotecário (API):
    - verifica se o livro existe
    - checa se está disponível
    - registra o empréstimo

3. O sistema executa tudo no banco de dados

4. O bibliotecário responde:
    - 👉 “Aqui está o livro” (ou “não disponível”)

### 🧑‍💻 Quem usa APIs?
APIs estão em todo lugar:
- Sites
- Aplicativos
- Sistemas empresariais
- Scripts em Python
- Integrações entre empresas

Exemplos:
- App de banco
- Spotify
- iFood
- Instagram
- Sistemas internos

## 🔄 Cliente x Servidor
Em APIs sempre temos:
- 🧑‍💻 Cliente → quem faz o pedido
- 🖥️ Servidor → quem processa e responde

Fluxo:

Cliente ➜ Requisição ➜ Servidor

Servidor ➜ Resposta ➜ Cliente

## 🔄 O que são requisições?
Uma **requisição (request)** é um **pedido** enviado para a API.

Ela pode conter:
- 📍 URL / Endpoint (onde)
- ⚙️ Método HTTP (o que fazer)
- 🧾 Headers (quem você é, tipo do dado, token…)
- 📦 Body (dados enviados, se houver)

> “API, verifica se o item de id 5 está disponível”

**👉 Você está dizendo:**
- o que quer (consultar)
- sobre o que (item 5)

## 📥 O que é uma Response (Resposta)?
É o retorno do servidor.

Ela contém:
- 🔢 Status Code
- 🧾 Headers
- 📦 Body (normalmente JSON)

**Exemplo de resposta:**

```json
{
  "id": 10,
  "nome": "Ana",
  "itens_emprestados": 2
}
```
> 👉 É a resposta do sistema para o pedido feito.

## 🧭 O que é um Endpoint?
Um endpoint é um **caminho específico** dentro da API.

**🏢 Analogia**

Se a API fosse um prédio:
- a API é o prédio inteiro
- o domínio é o endereço do prédio
- o endpoint é a sala exata onde você vai.

Exemplo:

```bash
https://api.exemplo.com/itens/5
```

> - ``https://api.exemplo.com`` -> API (servidor)
> - ``/itens/5`` → endpoint

O endpoint representa um **recurso do sistema:**

- /usuarios
- /itens
- /emprestimos

## 🌐 Protocolos HTTP / HTTPS
Para dois sistemas conversarem, eles precisam falar o **mesmo idioma**.

Esse idioma é o **HTTP**.

Ele define:
- como enviar pedidos
- como responder
- como estruturar dados
- como indicar erros

**HTTPS** é o HTTP com segurança e criptografia 🔒

### 🔹 Métodos (Verbos) HTTP
Os **verbos HTTP** dizem **o que você quer fazer** com um recurso.

#### 🔸 **GET — Buscar dados**
Usado para **consultar informações**.

📌 Não altera nada no servidor.

Exemplos:
```bash
GET /itens
GET /itens/5
```
📚 Analogia:

> “Me mostra esse item”


#### 🔸 **POST — Criar dados**
Usado para **criar um novo recurso**.

📌 Envia dados no body da requisição.

Exemplo:
```bash
POST /emprestimos
```
📚 Analogia:

> “Registrar um empréstimo”

#### 🔸 **PUT — Atualizar tudo**
Usado para **atualizar um recurso inteiro**.

Exemplo:
```bash
PUT /usuarios/10
```
📚 Analogia:

> “Atualiza todos os dados desse usuário”

#### 🔸 **DELETE — Remover dados**
Usado para **deletar um recurso**.

Exemplo:
```bash
DELETE /emprestimos/10
```
📚 Analogia:

> “Remover esse empréstimo”

### 🧩 Como uma API funciona na prática

Toda ação em uma API é:

👉 **Verbo (o que fazer)** + **Endpoint (em quê)**

**📚 Exemplos na biblioteca:**
- GET /itens                → ver todos os itens
- GET /itens/1              → ver um item específico
- POST /emprestimos         → pegar item
- DELETE /emprestimos/10    → devolver item

> 💥 Isso é exatamente o que nosso sistema já faz — só que agora acessível por outros sistemas.

## 🚦 Status Codes mais comuns
1. 🟢 Sucesso
  - 200 OK
  - 201 Created

2. 🟡 Erro do cliente
  - 400 Bad Request
  - 401 Unauthorized
  - 404 Not Found

3. 🔴 Erro do servidor
  - 500 Internal Server Error

> 👉 O código diz o que aconteceu.

## 🧠 Resumo final

Uma API é:

- um intermediário entre sistemas
- que recebe pedidos (requests)
- processa no servidor
- e devolve respostas (responses)

Ela usa:

- HTTP (idioma)
- endpoints (caminhos)
- métodos (ações)
- status codes (resultado)

**🔄 Agora vamos ver isso acontecendo na prática**

Até aqui você entendeu:
- o que é API
- como funciona (request/response)

👉 Mas ainda falta ver isso acontecendo de verdade.

### 🧪 Consumindo uma API usando requests

> **Antes de criar** uma API… Vamos **usar uma** pronta.

#### **📌 API de teste: JSONPlaceholder**

**📌 O que é?**

Uma API falsa feita para aprendizado.

- ✔ Sem login
- ✔ Sem risco
- ✔ Simula um sistema real

##### **🔸 Fazendo um GET (buscar dados)**
```python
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
```

**🧠 O que aconteceu aqui?**

Você fez exatamente isso:

> “API, me traga os usuários”

E recebeu:
- ✔ status code
- ✔ dados em JSON

##### **🔸 Fazendo um POST (Criando um novo usuário)**

Até agora usamos ``GET``, que serve para buscar dados.

Agora vamos usar ``POST``, que serve para **enviar dados** para a API, normalmente para **criar um novo recurso**.

**🔄 O que acontece quando faço um POST?**

Quando você faz um POST:

- Seu programa envia um **body** (normalmente JSON)
- O servidor recebe esses dados
- O servidor processa
- O servidor cria um novo recurso
- O servidor devolve uma response (geralmente com status 201)

Em uma API real:
- ✅ O dado entra no banco de dados
- ✅ O usuário passa a existir
- ✅ Um novo id é gerado

**⚠️ Importante sobre a API que estamos usando**

A JSONPlaceholder é uma **API de testes**.

Ela:
- recebe o POST
- valida os dados
- retorna como se tivesse criado
- **mas não salva de verdade**

👉 Ou seja:

> ela **simula** o comportamento de um servidor real.

- Isso é ótimo pra aprender, porque:
- não quebra nada
- não precisa de login
- não tem risco

```python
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
```

**💥 AGORA O CLIQUE IMPORTANTE**

Você acabou de:
- ✔ Fazer requisição
- ✔ Receber resposta
- ✔ Usar uma API real

**🧠 Tradução mental**

Antes você fazia:

```python
Usuario("João")
```

Agora você fez:

```bash
POST /users
```

### 🚀 Agora sim podemos criar a nossa API

👉 Você já construiu a lógica de uma API no seu sistema de biblioteca.

> Agora podemos expor isso para o mundo usando **Flask**.

### **🧠 O que é o Flask?**

O **Flask** é uma biblioteca Python usada para **criar APIs e aplicações web.**

👉 Com ele, conseguimos:

- criar endpoints
- receber requisições
- devolver respostas
- conectar com nosso sistema

💡 Em outras palavras:

> O Flask vai transformar o seu sistema de biblioteca em uma API de verdade.

**⚡ Primeiro Exemplo:**

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "API Biblioteca"

app.run()
```

**🧠 O que está acontecendo aqui?**
- ``Flask(__name__)``       → cria a aplicação
- ``@app.route("/")``       → define um endpoint
- ``home()``                → função executada quando alguém acessa ``/``
- ``app.run()``             → inicia o servidor

👉 Se você abrir no navegador:

``http://localhost:5000``

Vai ver:

``API Biblioteca``

**🧠 O que isso significa?**

Agora você criou um sistema que responde quando alguém acessa:

``http://localhost:5000``

**💥 Conexão final (ESSENCIAL)**

Antes:

> 👉 Você usava API dos outros

Agora:

> 👉 Você está criando a sua própria API

#### 🧱 Agora vamos conectar com nosso sistema

Crie um arquivo chamado ``app.py``

**🔌 Setup inicial**

```python
from flask import Flask, request, jsonify
from classes import Usuario, Livro, Revista, Banco

app = Flask(__name__)
Banco.criar_tabelas()


# =========================
# 👤 USUÁRIOS
# =========================
@app.route("/usuarios")
def listar_usuarios():
    cursor = Banco.conectar()
    cursor.execute("SELECT * FROM usuarios")
    dados = cursor.fetchall()

    lista = []
    for user in dados:
        lista.append({
            "id": user[0],
            "nome": user[1]
        })

    return jsonify(lista)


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
    cursor = Banco.conectar()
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
```


