import datetime
import math


class Partida:
    def __init__(self, username_jogador, nome_jogo, pontuacao, data_partida=None):
        if not isinstance(username_jogador, str) or not username_jogador.strip():
            raise ValueError("A partida tem de estar associada a um jogador.")
        if not isinstance(nome_jogo, str) or not nome_jogo.strip():
            raise ValueError("A partida tem de identificar o jogo.")
        if not isinstance(pontuacao, (int, float)) or isinstance(pontuacao, bool):
            raise ValueError("A pontuação tem de ser numérica.")
        if not math.isfinite(pontuacao) or pontuacao < 0:
            raise ValueError("A pontuação tem de ser finita e não negativa.")

        if data_partida is None:
            data_partida = datetime.datetime.now()
        if not isinstance(data_partida, datetime.datetime):
            raise ValueError("A data da partida tem de ser um objeto datetime.")

        self._username_jogador = username_jogador.strip()
        self._nome_jogo = nome_jogo.strip()
        self._pontuacao = pontuacao
        self._data_partida = data_partida

    def get_username_jogador(self):
        return self._username_jogador

    def get_nome_jogo(self):
        return self._nome_jogo

    def get_pontuacao(self):
        return self._pontuacao

    def get_data_partida(self):
        return self._data_partida

    def __str__(self):
        return (
            f"{self._data_partida.strftime('%d/%m/%Y %H:%M')} | "
            f"{self._nome_jogo} | Pontuação: {self._pontuacao}"
        )
