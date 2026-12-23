import random

from jogo import Jogo


class PedraPapelTesoura(Jogo):
    """Versão à melhor de cinco rondas: vence quem chegar primeiro a três."""

    def get_nome(self):
        return "Pedra, Papel ou Tesoura"

    def get_instrucoes(self):
        return (
            "Joga contra o computador, escolhendo pedra, papel ou tesoura.\n"
            "Pedra vence tesoura, tesoura vence papel e papel vence pedra.\n"
            "A partida termina quando um dos lados alcançar 3 vitórias. Os empates não contam como vitórias.\n"
            "Pontuação: 100 pontos de base, menos 25 por derrota e menos 5 por empate; nunca fica abaixo de zero."
        )

    @staticmethod
    def calcular_pontuacao(derrotas, empates):
        return max(0, 100 - derrotas * 25 - empates * 5)

    def jogar(self):
        opcoes = ("pedra", "papel", "tesoura")
        vence = {"pedra": "tesoura", "tesoura": "papel", "papel": "pedra"}
        vitorias_jogador = 0
        vitorias_computador = 0
        empates = 0

        print("\n=== PEDRA, PAPEL OU TESOURA ===")
        while vitorias_jogador < 3 and vitorias_computador < 3:
            print(
                f"\nResultado: tu {vitorias_jogador} - {vitorias_computador} computador "
                f"| Empates: {empates}"
            )
            escolha = input("Escolhe pedra, papel ou tesoura: ").strip().casefold()
            if escolha not in opcoes:
                print("Escolha inválida. Escreve pedra, papel ou tesoura.")
                continue

            computador = random.choice(opcoes)
            print(f"Tu: {escolha} | Computador: {computador}")

            if escolha == computador:
                empates += 1
                print("Empate nesta ronda.")
            elif vence[escolha] == computador:
                vitorias_jogador += 1
                print("Ganhaste a ronda!")
            else:
                vitorias_computador += 1
                print("O computador ganhou a ronda.")

        pontuacao = self.calcular_pontuacao(vitorias_computador, empates)
        if vitorias_jogador == 3:
            print("\nParabéns! Ganhaste a partida.")
        else:
            print("\nO computador venceu a partida. Boa tentativa!")

        print(f"Resultado final: tu {vitorias_jogador} - {vitorias_computador} computador")
        print(f"Pontuação: {pontuacao}")
        return pontuacao
