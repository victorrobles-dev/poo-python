from rich import print, inspect

class Caneta:
    def __init__(self, cor="azul"):
        
        match cor.lower().strip():
            case "azul":
                print(f"[cyan]{self.escrever()}[/]")
            case "vermelho":
                print(f"[red]{self.escrever()}[/]")
            case "verde":
                print(f"[green]{self.escrever()}[/]")

        self.cor = cor

    def destampar(self):
        pass

    def escrever(self, msg=""):
        return f"{msg}"

    

c1 = Caneta("vermelha")
c1.escrever("Testando a caneta")
# inspect(c1)