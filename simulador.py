class NodoArvore:
    def __init__(self, pergunta=None, cor=None):
        self.pergunta = pergunta
        self.cor = cor
        self.sim = None
        self.nao = None

class Fila:
    def __init__(self):
        self.itens = []

    def enfileirar(self, item):
        self.itens.append(item)

    def desenfileirar(self):
        if not self.vazia():
            return self.itens.pop(0)
        return None

    def vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

def montar_arvore():
    raiz = NodoArvore("O paciente está respirando? (s/n): ")
    raiz.nao = NodoArvore(cor="Vermelho")
    raiz.sim = NodoArvore("Está consciente? (s/n): ")
    raiz.sim.nao = NodoArvore(cor="Laranja")
    raiz.sim.sim = NodoArvore("Está com dor intensa? (s/n): ")
    raiz.sim.sim.sim = NodoArvore(cor="Amarelo")
    raiz.sim.sim.nao = NodoArvore(cor="Verde")
    return raiz

def triagem(arvore):
    nodo = arvore
    while nodo.cor is None:
        resposta = input(nodo.pergunta).lower()
        if resposta == "s":
            nodo = nodo.sim
        else:
            nodo = nodo.nao
    return nodo.cor

def main():
    filas = {
        "Vermelho": Fila(),
        "Laranja": Fila(),
        "Amarelo": Fila(),
        "Verde": Fila(),
        "Azul": Fila()
    }

    arvore = montar_arvore()

    while True:
        print("\n=== SISTEMA DE TRIAGEM MANCHESTER ===")
        print("1 - Cadastrar paciente")
        print("2 - Chamar paciente")
        print("3 - Mostrar status das filas")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do paciente: ")
            cor = triagem(arvore)
            if cor == "Vermelho":
                print("Cor atribuída: Vermelho - Emergência")
            elif cor == "Laranja":
                print("Cor atribuída: Laranja - Muito urgente")
            elif cor == "Amarelo":
                print("Cor atribuída: Amarelo - Urgente")
            elif cor == "Verde":
                print("Cor atribuída: Verde - Pouco urgente")
            else:
                print("Cor atribuída: Azul - Não urgente")
            filas[cor].enfileirar(nome)
            print(f"Paciente {nome} adicionado à fila {cor}.")

        elif opcao == "2":
            ordem = ["Vermelho", "Laranja", "Amarelo", "Verde", "Azul"]
            chamado = None
            for cor in ordem:
                if not filas[cor].vazia():
                    chamado = filas[cor].desenfileirar()
                    print(f"Chamando paciente da fila {cor}: {chamado}")
                    break
            if chamado is None:
                print("Nenhum paciente nas filas.")

        elif opcao == "3":
            for cor, fila in filas.items():
                print(f"Fila {cor}: {fila.tamanho()} paciente(s)")

        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
