# 1) Usuario e Cliente (herança simples)
class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def exibir_informacoes(self):
        return f"Nome: {self.nome} | E-mail: {self.email}"

    def saudacao(self):
        return "Olá, usuário"


class Cliente(Usuario):
    def __init__(self, nome, email, saldo=0.0):
        super().__init__(nome, email)   # inicializa atributos de Usuario
        self.saldo = saldo

    # sobrescrita (override)
    def saudacao(self):
        return "Olá, cliente"


# Teste Cliente
c = Cliente("Ana", "ana@example.com", 150.0)
print("Atributos do Cliente:", c.nome, c.email, c.saldo)
print("Método herdado exibir_informacoes():", c.exibir_informacoes())
print("Saudação (override em Cliente):", c.saudacao())
print("Saudação da classe base (chamada direta):", Usuario.saudacao(c))
print("-" * 60)


# 2) Funcionario -> Gerente (cadeia de herança)
class Funcionario(Usuario):
    def __init__(self, nome, email, matricula):
        super().__init__(nome, email)
        self.matricula = matricula


class Gerente(Funcionario):
    def __init__(self, nome, email, matricula, setor):
        super().__init__(nome, email, matricula)
        self.setor = setor


g = Gerente("Bruno", "bruno@example.com", "FUNC123", "TI")
print("Gerente:", g.nome, g.email, g.matricula, g.setor)
print("Info (herdado de Usuario):", g.exibir_informacoes())
print("-" * 60)


# 3) Múltipla herança: Autenticacao + Permissao -> Administrador
class Autenticacao:
    def login(self, usuario, senha):
        # Simples demonstração
        return f"Login de {usuario} realizado."

    def status(self):
        return "Status de autenticação"


class Permissao:
    def verificar_permissao(self, nivel):
        return f"Permissão nível {nivel} verificada."

    def status(self):
        return "Status de permissão"


class Administrador(Autenticacao, Permissao):
    pass
    # Se quiser, poderia herdar também de Usuario:
    # class Administrador(Autenticacao, Permissao, Usuario): ...


adm = Administrador()
print(adm.login("admin", "123456"))
print(adm.verificar_permissao(5))

# Qual status() é chamado?
print("status() chamado em Administrador:", adm.status())
print("Ordem de resolução de métodos (MRO):")
print(Administrador.__mro__)
