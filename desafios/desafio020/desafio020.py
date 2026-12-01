from rich.panel import Panel
from rich import print

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = []


    def adicionar_favoritos(self, game):
        self.favoritos.append(game)

    
    def ficha(self):
        conteudo = f"Nome real: [black on white]{self.nome}[/]"
        conteudo += f"\n[green]Jogos favoritos:[/] "
        for num, game in enumerate(self.favoritos):
            conteudo += f"\n:video_game: {game}"
        painel = Panel(conteudo, title=f"Jogador(a): {self.nick}", width=50)
        print(painel)

# declaração de objetos
j1 = Gamer("Victor", "Sapor")
j1.adicionar_favoritos("Red Dead Redemption")
j1.adicionar_favoritos("Doom Eternal")
j1.adicionar_favoritos("Resident Evil")
j1.ficha()

j2 = Gamer("Maria", "Dask")
j2.adicionar_favoritos("Toy Story 3")
j2.adicionar_favoritos("Stardew Valley")
j2.adicionar_favoritos("Grounded")
j2.ficha()