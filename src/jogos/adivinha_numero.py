import random

from jogo import Jogo


class AdivinhaNumero(Jogo):
    def get_nome(self):
        return "Adivinha o Número"

    def get_instrucoes(self):
        return (
            "O computador escolhe um número entre 1 e 100.\n"
            "Introduz tentativas até descobrires o número.\n"
            "Depois de cada tentativa válida, receberás uma indicação sobre se o número secreto é maior ou menor.\n"
            "A pontuação começa em 100 e diminui 10 pontos por cada tentativa adicional."
        )

    @staticmethod
    def calcular_pontuacao(tentativas):
        return max(0, 100 - 10 * (tentativas - 1))

    def jogar(self):
        numero_secreto = random.randint(1, 100)
        tentativas = 0

        print("\n=== ADIVINHA O NÚMERO ===")
        print("Tenta descobrir o número entre 1 e 100.")

        while True:
            entrada = input("A tua tentativa: ").strip()

            try:
                tentativa = int(entrada)
            except ValueError:
                print("Entrada inválida. Introduz um número inteiro.")
                continue

            if tentativa < 1 or tentativa > 100:
                print("Número fora do intervalo. Escolhe um valor entre 1 e 100.")
                continue

            tentativas += 1

            if tentativa < numero_secreto:
                print("O número secreto é superior.")
            elif tentativa > numero_secreto:
                print("O número secreto é inferior.")
            else:
                pontuacao = self.calcular_pontuacao(tentativas)
                print(f"Parabéns! Descobriste o número em {tentativas} tentativa(s).")
                print(f"Pontuação obtida: {pontuacao}")
                return pontuacao
