import datetime


class Jogador:
    def __init__(self, username, nome_apresentacao,
                 data_criacao=None, ultima_utilizacao=None):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("O username tem de ser uma string não vazia.")

        self._username = username.strip()
        self._nome_apresentacao = ""
        self.set_nome_apresentacao(nome_apresentacao)

        agora = datetime.datetime.now()

        if data_criacao is None:
            self._data_criacao = agora
        elif isinstance(data_criacao, datetime.datetime):
            self._data_criacao = data_criacao
        else:
            raise ValueError("A data de criação tem de ser um objeto datetime.")

        if ultima_utilizacao is None:
            self._ultima_utilizacao = self._data_criacao
        elif isinstance(ultima_utilizacao, datetime.datetime):
            self._ultima_utilizacao = ultima_utilizacao
        else:
            raise ValueError("A última utilização tem de ser um objeto datetime.")

    def get_username(self):
        return self._username

    def get_nome_apresentacao(self):
        return self._nome_apresentacao

    def get_data_criacao(self):
        return self._data_criacao

    def get_ultima_utilizacao(self):
        return self._ultima_utilizacao

    def set_nome_apresentacao(self, nome_apresentacao):
        if not isinstance(nome_apresentacao, str):
            raise ValueError("O nome de apresentação tem de ser uma string.")

        nome_apresentacao = nome_apresentacao.strip()
        if not nome_apresentacao:
            raise ValueError("O nome de apresentação não pode estar vazio.")

        self._nome_apresentacao = nome_apresentacao

    def set_ultima_utilizacao(self, ultima_utilizacao):
        if not isinstance(ultima_utilizacao, datetime.datetime):
            raise ValueError("A última utilização tem de ser uma data válida.")

        self._ultima_utilizacao = ultima_utilizacao

    def __str__(self):
        return (
            f"Username: {self._username}\n"
            f"Nome: {self._nome_apresentacao}\n"
            f"Data de criação: {self._data_criacao.strftime('%d/%m/%Y %H:%M')}\n"
            f"Última utilização: {self._ultima_utilizacao.strftime('%d/%m/%Y %H:%M')}"
        )
