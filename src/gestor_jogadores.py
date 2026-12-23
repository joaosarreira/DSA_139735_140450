import csv
import datetime
from pathlib import Path

from jogador import Jogador


class GestorJogadores:
    """Carrega, consulta e guarda os perfis dos jogadores."""

    def __init__(self, caminho_ficheiro=None):
        if caminho_ficheiro is None:
            pasta_projeto = Path(__file__).resolve().parent.parent
            caminho_ficheiro = pasta_projeto / "data" / "jogadores.txt"

        self._caminho_ficheiro = Path(caminho_ficheiro)
        self._jogadores = []
        self.carregar_jogadores()

    def carregar_jogadores(self):
        self._jogadores = []
        self._caminho_ficheiro.parent.mkdir(parents=True, exist_ok=True)

        if not self._caminho_ficheiro.exists() or self._caminho_ficheiro.stat().st_size == 0:
            self.guardar_jogadores()
            return

        try:
            with open(self._caminho_ficheiro, "r", newline="", encoding="utf-8") as ficheiro:
                leitor = csv.DictReader(ficheiro)
                campos = {"username", "nome_apresentacao", "data_criacao", "ultima_utilizacao"}
                if not campos.issubset(set(leitor.fieldnames or [])):
                    raise RuntimeError("O cabeçalho de jogadores.txt não tem os campos necessários.")

                for linha in leitor:
                    try:
                        jogador = Jogador(
                            linha["username"],
                            linha["nome_apresentacao"],
                            datetime.datetime.fromisoformat(linha["data_criacao"]),
                            datetime.datetime.fromisoformat(linha["ultima_utilizacao"])
                        )
                        if not self.username_existe(jogador.get_username()):
                            self._jogadores.append(jogador)
                    except (KeyError, TypeError, ValueError):
                        print("Aviso: foi ignorado um registo inválido em jogadores.txt.")
        except (OSError, csv.Error) as erro:
            raise RuntimeError(f"Não foi possível ler jogadores.txt: {erro}")

    def guardar_jogadores(self):
        self._caminho_ficheiro.parent.mkdir(parents=True, exist_ok=True)
        campos = ["username", "nome_apresentacao", "data_criacao", "ultima_utilizacao"]

        try:
            with open(self._caminho_ficheiro, "w", newline="", encoding="utf-8") as ficheiro:
                escritor = csv.DictWriter(ficheiro, fieldnames=campos)
                escritor.writeheader()
                for jogador in self._jogadores:
                    escritor.writerow({
                        "username": jogador.get_username(),
                        "nome_apresentacao": jogador.get_nome_apresentacao(),
                        "data_criacao": jogador.get_data_criacao().isoformat(),
                        "ultima_utilizacao": jogador.get_ultima_utilizacao().isoformat()
                    })
        except OSError as erro:
            raise RuntimeError(f"Não foi possível guardar jogadores.txt: {erro}")

    def username_existe(self, username):
        return self.procurar_jogador(username) is not None

    def procurar_jogador(self, username):
        if not isinstance(username, str):
            return None

        username_procurado = username.strip().casefold()
        for jogador in self._jogadores:
            if jogador.get_username().casefold() == username_procurado:
                return jogador
        return None

    def adicionar_jogador(self, username, nome_apresentacao):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("O username não pode estar vazio.")
        if self.username_existe(username):
            raise ValueError("Já existe um jogador com esse username.")

        jogador = Jogador(username, nome_apresentacao)
        self._jogadores.append(jogador)
        try:
            self.guardar_jogadores()
        except RuntimeError:
            self._jogadores.pop()
            raise
        return jogador

    def listar_jogadores(self):
        return list(self._jogadores)
