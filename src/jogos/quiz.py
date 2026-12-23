import random

from jogo import Jogo


class Quiz(Jogo):
    """Mini-jogo adicional de cultura geral com perguntas definidas em Python."""

    def __init__(self):
        # O banco de perguntas faz parte do próprio módulo Python.
        # Para acrescentar perguntas, adicionam-se novos dicionários a esta lista.
        self._perguntas = [
            {
                "pergunta": "Qual é a capital de Portugal?",
                "opcoes": {"A": "Porto", "B": "Lisboa", "C": "Coimbra", "D": "Faro"},
                "resposta": "B"
            },
            {
                "pergunta": "Qual destas estruturas armazena pares chave-valor em Python?",
                "opcoes": {"A": "list", "B": "tuple", "C": "dict", "D": "set"},
                "resposta": "C"
            },
            {
                "pergunta": "Quantos bits tem um byte?",
                "opcoes": {"A": "4", "B": "8", "C": "16", "D": "32"},
                "resposta": "B"
            },
            {
                "pergunta": "Qual é o planeta conhecido como Planeta Vermelho?",
                "opcoes": {"A": "Vénus", "B": "Júpiter", "C": "Marte", "D": "Saturno"},
                "resposta": "C"
            },
            {
                "pergunta": "Qual é o resultado de 3 ** 2 em Python?",
                "opcoes": {"A": "6", "B": "8", "C": "9", "D": "12"},
                "resposta": "C"
            },
            {
                "pergunta": "Que estrutura é normalmente usada para repetir enquanto uma condição for verdadeira?",
                "opcoes": {"A": "if", "B": "while", "C": "class", "D": "import"},
                "resposta": "B"
            },
            {
                "pergunta": "Qual destes comandos permite consultar o estado de um repositório Git?",
                "opcoes": {"A": "git status", "B": "git start", "C": "git open", "D": "git run"},
                "resposta": "A"
            },
            {
                "pergunta": "Que função Python permite obter o número de elementos de uma lista?",
                "opcoes": {"A": "size()", "B": "countall()", "C": "len()", "D": "total()"},
                "resposta": "C"
            },
            {
                "pergunta": "Qual é o maior oceano da Terra?",
                "opcoes": {"A": "Atlântico", "B": "Índico", "C": "Ártico", "D": "Pacífico"},
                "resposta": "D"
            },
            {
                "pergunta": "Qual é a palavra-chave usada para criar uma função em Python?",
                "opcoes": {"A": "class", "B": "def", "C": "loop", "D": "function"},
                "resposta": "B"
            },
            {
                "pergunta": "Qual é o resultado de 17 // 5 em Python?",
                "opcoes": {"A": "2", "B": "3", "C": "3.4", "D": "4"},
                "resposta": "B"
            },
            {
                "pergunta": "Qual destes componentes executa instruções de um programa?",
                "opcoes": {"A": "CPU", "B": "Monitor", "C": "Rato", "D": "Coluna"},
                "resposta": "A"
            }
        ]

    def get_nome(self):
        return "Quiz de Cultura Geral"

    def get_instrucoes(self):
        return (
            "Responde a 5 perguntas de escolha múltipla, selecionadas aleatoriamente do banco de perguntas.\n"
            "Em cada pergunta, escolhe a opção A, B, C ou D. Cada resposta correta vale 20 pontos.\n"
            "Não há penalização por respostas erradas. A pontuação máxima é 100 pontos."
        )

    def _carregar_perguntas(self):
        validas = []
        for pergunta in self._perguntas:
            opcoes = pergunta.get("opcoes")
            resposta = pergunta.get("resposta")
            texto = pergunta.get("pergunta")
            if (isinstance(texto, str) and isinstance(opcoes, dict)
                    and all(letra in opcoes for letra in ("A", "B", "C", "D"))
                    and resposta in ("A", "B", "C", "D")):
                validas.append(pergunta)

        if len(validas) < 5:
            raise RuntimeError("O módulo quiz.py precisa de pelo menos 5 perguntas válidas.")
        return validas

    @staticmethod
    def calcular_pontuacao(respostas_corretas):
        return respostas_corretas * 20

    def jogar(self):
        perguntas = random.sample(self._carregar_perguntas(), 5)
        corretas = 0
        letras = ("A", "B", "C", "D")

        print("\n=== QUIZ DE CULTURA GERAL ===")
        for indice, pergunta in enumerate(perguntas, start=1):
            print(f"\nPergunta {indice}/5: {pergunta['pergunta']}")
            for letra in letras:
                print(f"  {letra}) {pergunta['opcoes'][letra]}")

            resposta = input("A tua resposta [A/B/C/D]: ").strip().upper()
            while resposta not in letras:
                print("Opção inválida. Escolhe A, B, C ou D.")
                resposta = input("A tua resposta [A/B/C/D]: ").strip().upper()

            if resposta == pergunta["resposta"]:
                corretas += 1
                print("Correto!")
            else:
                print(f"Não foi desta. A resposta certa era {pergunta['resposta']}.")

        pontuacao = self.calcular_pontuacao(corretas)
        print(f"\nAcertaste {corretas} em 5 perguntas.")
        print(f"Pontuação final: {pontuacao}/100")
        return pontuacao
