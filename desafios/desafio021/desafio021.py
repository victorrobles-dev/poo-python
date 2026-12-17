from rich import print, inspect

class Caneta:
    def __init__(self, cor="azul"):
        escolha = ""
        match cor.lower().strip():
            case "azul":
                escolha = "[cyan]"
            case "vermelho" | "vermelha":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[white]"
        self.cor = escolha
        self.tampada = True


    def escrever(self, msg):
            if self.tampada:
                print(f":prohibited: A {self.cor}{msg} caneta[/] está tampada" , end='')
            else:
                 print(f"{self.cor}{msg}[/]", end='')


    def quebrar_linha(self, qtd=1):
        print(f"\n" * qtd)

    
    def tampar(self):
        self.tampada = True

    
    def destampar(self):
        self.tampada = False

# declaração de objetos
c1 = Caneta("vermelha")
c2 = Caneta("azul")
c3 = Caneta("verde")

c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever("Testando a caneta vermelha")
c1.quebrar_linha(2)
c2.escrever("Testando a caneta azul")
c2.quebrar_linha(2)
c3.escrever("Testando a caneta verde")
c3.quebrar_linha(2)
#inspect(c1)