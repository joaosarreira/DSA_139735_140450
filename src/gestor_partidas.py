import csv
import datetime
from pathlib import Path

from partida import Partida


class GestorPartidas:
    """Mantém o histórico de partidas e disponibiliza filtros por jogador/jogo."""

    def __init__(self, caminho_ficheiro=None):
        if caminho_ficheiro is None:
            pasta_projeto = Path(__file__).resolve().parent.parent
            caminho_ficheiro = pasta_projeto / "data" / "partidas.txt"

        self._caminho_ficheiro = Path(caminho_ficheiro)
        self._partidas = []
        self.carregar_partidas()

    def carregar_partidas(self):
        self._partidas = []
        self._caminho_ficheiro.parent.mkdir(parents=True, exist_ok=True)

        if not self._caminho_ficheiro.exists() or self._caminho_ficheiro.stat().st_size == 0:
            self.guardar_partidas()
            return

        try:
            with open(self._caminho_ficheiro, "r", newline="", encoding="utf-8") as ficheiro:
                leitor = csv.DictReader(ficheiro)
                campos = {"username_jogador", "nome_jogo", "data_partida", "pontuacao"}
                if not campos.issubset(set(leitor.fieldnames or [])):
                    raise RuntimeError("O cabeçalho de partidas.txt não tem os campos necessários.")

                for linha in leitor:
                    try:
                        partida = Partida(
                            linha["username_jogador"],
                            linha["nome_jogo"],
                            float(linha["pontuacao"]),
                            datetime.datetime.fromisoformat(linha["data_partida"])
                        )
                        self._partidas.append(partida)
                    except (KeyError, TypeError, ValueError):
                        print("Aviso: foi ignorado um registo inválido em partidas.txt.")
        except (OSError, csv.Error) as erro:
            raise RuntimeError(f"Não foi possível ler partidas.txt: {erro}")

    def guardar_partidas(self):
        self._caminho_ficheiro.parent.mkdir(parents=True, exist_ok=True)
        campos = ["username_jogador", "nome_jogo", "data_partida", "pontuacao"]

        try:
            with open(self._caminho_ficheiro, "w", newline="", encoding="utf-8") as ficheiro:
                escritor = csv.DictWriter(ficheiro, fieldnames=campos)
                escritor.writeheader()
                for partida in self._partidas:
                    escritor.writerow({
                        "username_jogador": partida.get_username_jogador(),
                        "nome_jogo": partida.get_nome_jogo(),
                        "data_partida": partida.get_data_partida().isoformat(),
                        "pontuacao": partida.get_pontuacao()
                    })
        except OSError as erro:
            raise RuntimeError(f"Não foi possível guardar partidas.txt: {erro}")

    def registar_partida(self, partida):
        if not isinstance(partida, Partida):
            raise ValueError("Só é possível registar objetos da classe Partida.")

        self._partidas.append(partida)
        try:
            self.guardar_partidas()
        except RuntimeError:
            self._partidas.pop()
            raise

    def listar_partidas(self, username=None, nome_jogo=None):
        resultados = list(self._partidas)

        if username is not None:
            username = username.casefold()
            resultados = [
                partida for partida in resultados
                if partida.get_username_jogador().casefold() == username
            ]

        if nome_jogo is not None:
            nome_jogo = nome_jogo.casefold()
            resultados = [
                partida for partida in resultados
                if partida.get_nome_jogo().casefold() == nome_jogo
            ]

        return sorted(resultados, key=lambda partida: partida.get_data_partida(), reverse=True)
