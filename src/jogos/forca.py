import random
from pathlib import Path

from jogo import Jogo


class Forca(Jogo):
    """Jogo da Forca com palavras carregadas de um ficheiro externo."""

    def __init__(self, caminho_palavras=None):
        if caminho_palavras is None:
            raiz_projeto = Path(__file__).resolve().parents[2]
            caminho_palavras = raiz_projeto / "data" / "words.txt"
        self._caminho_palavras = Path(caminho_palavras)

    def get_nome(self):
        return "Jogo da Forca"

    def get_instrucoes(self):
        return (
            "Descobre a palavra secreta, introduzindo uma letra de cada vez.\n"
            "As letras corretas aparecem nas respetivas posições. Cada letra errada conta como um erro.\n"
            "Tens no máximo 6 erros. A partida termina quando descobrires a palavra ou esgotares os erros.\n"
            "Pontuação: 100 pontos menos 15 por erro e 2 por tentativa; uma derrota vale 0 pontos."
        )

    def _carregar_palavras(self):
        try:
            with open(self._caminho_palavras, "r", encoding="utf-8") as ficheiro:
                palavras = [linha.strip().casefold() for linha in ficheiro if linha.strip()]
        except OSError as erro:
            raise RuntimeError(f"Não foi possível carregar words.txt: {erro}")

        palavras_validas = [palavra for palavra in palavras if palavra.isalpha() and len(palavra) >= 3]
        if not palavras_validas:
            raise RuntimeError("O ficheiro words.txt não contém palavras válidas.")
        return palavras_validas

    @staticmethod
    def calcular_pontuacao(vitoria, erros, tentativas):
        if not vitoria:
            return 0
        return max(0, 100 - erros * 15 - tentativas * 2)

    @staticmethod
    def _mostrar_palavra(palavra, letras_usadas):
        return " ".join(letra if letra in letras_usadas else "_" for letra in palavra)

    @staticmethod
    def _mostrar_estado(erros):
        desenhos = [
            "  +---+\n  |   |\n      |\n      |\n      |\n=========",
            "  +---+\n  |   |\n  O   |\n      |\n      |\n=========",
            "  +---+\n  |   |\n  O   |\n  |   |\n      |\n=========",
            "  +---+\n  |   |\n  O   |\n /|   |\n      |\n=========",
            "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n=========",
            "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n=========",
            "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n========="
        ]
        print(desenhos[min(erros, 6)])

    def jogar(self):
        palavra = random.choice(self._carregar_palavras())
        letras_usadas = []
        erros = 0
        tentativas = 0
        limite_erros = 6

        print("\n=== JOGO DA FORCA ===")
        while erros < limite_erros and any(letra not in letras_usadas for letra in palavra):
            print()
            self._mostrar_estado(erros)
            print("Palavra: " + self._mostrar_palavra(palavra, letras_usadas))
            print("Letras utilizadas: " + (", ".join(letras_usadas) if letras_usadas else "nenhuma"))
            print(f"Erros: {erros}/{limite_erros}")

            letra = input("Introduz uma letra: ").strip().casefold()
            if len(letra) != 1 or not letra.isalpha():
                print("Entrada inválida. Introduz apenas uma letra.")
                continue
            if letra in letras_usadas:
                print("Já utilizaste essa letra. Experimenta outra.")
                continue

            letras_usadas.append(letra)
            tentativas += 1
            if letra in palavra:
                print("Boa! A letra existe na palavra.")
            else:
                erros += 1
                print("A letra não aparece na palavra.")

        vitoria = all(letra in letras_usadas for letra in palavra)
        print()
        self._mostrar_estado(erros)
        print(f"A palavra era: {palavra.upper()}")
        if vitoria:
            print("Parabéns! Descobriste a palavra.")
        else:
            print("Atingiste o limite de erros. Fica para a próxima!")

        pontuacao = self.calcular_pontuacao(vitoria, erros, tentativas)
        print(f"Pontuação: {pontuacao}")
        return pontuacao
