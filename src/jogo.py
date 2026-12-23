class Jogo:
    def get_nome(self):
        raise NotImplementedError("Cada jogo deve definir o seu nome.")

    def get_instrucoes(self):
        raise NotImplementedError("Cada jogo deve definir as suas instruções.")

    def jogar(self):
        raise NotImplementedError("Cada jogo deve implementar a sua partida e devolver uma pontuação.")
