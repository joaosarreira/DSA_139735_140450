import importlib


class CatalogoJogos:
    """Mantém em Python as definições dos mini-jogos disponíveis."""

    def __init__(self):
        # Para acrescentar um jogo, basta adicionar uma entrada a esta lista
        # e criar o respetivo módulo com a interface comum de Jogo.
        self._definicoes = [
            {
                "id": "adivinha_numero",
                "nome": "Adivinha o Número",
                "descricao": "Descobre o número secreto com o menor número de tentativas.",
                "modulo": "jogos.adivinha_numero",
                "classe": "AdivinhaNumero"
            },
            {
                "id": "pedra_papel_tesoura",
                "nome": "Pedra, Papel ou Tesoura",
                "descricao": "Enfrenta o computador numa partida à melhor de cinco rondas.",
                "modulo": "jogos.pedra_papel_tesoura",
                "classe": "PedraPapelTesoura"
            },
            {
                "id": "forca",
                "nome": "Jogo da Forca",
                "descricao": "Descobre a palavra antes de atingires o limite de erros.",
                "modulo": "jogos.forca",
                "classe": "Forca"
            },
            {
                "id": "quiz",
                "nome": "Quiz de Cultura Geral",
                "descricao": "Responde a cinco perguntas escolhidas aleatoriamente.",
                "modulo": "jogos.quiz",
                "classe": "Quiz"
            }
        ]
        self._jogos = []
        self.carregar_jogos()

    def carregar_jogos(self):
        self._jogos = []
        identificadores = []

        for definicao in self._definicoes:
            try:
                identificador = definicao["id"]
                nome = definicao["nome"]
                descricao = definicao["descricao"]
                modulo = definicao["modulo"]
                classe = definicao["classe"]

                if not all(isinstance(valor, str) and valor.strip()
                           for valor in (identificador, nome, descricao, modulo, classe)):
                    raise ValueError("Existem campos vazios ou inválidos.")
                if identificador in identificadores:
                    raise ValueError(f"O identificador '{identificador}' está repetido.")

                modulo_carregado = importlib.import_module(modulo)
                classe_jogo = getattr(modulo_carregado, classe)
                jogo = classe_jogo()

                metodos = ("get_nome", "get_instrucoes", "jogar")
                if not all(callable(getattr(jogo, metodo, None)) for metodo in metodos):
                    raise ValueError("O módulo não implementa a interface comum dos jogos.")
                if jogo.get_nome().casefold() != nome.casefold():
                    raise ValueError("O nome definido no catálogo não corresponde ao nome do módulo.")
                if not isinstance(jogo.get_instrucoes(), str):
                    raise ValueError("As instruções do jogo têm de ser texto.")

                identificadores.append(identificador)
                self._jogos.append({
                    "id": identificador,
                    "nome": nome,
                    "descricao": descricao,
                    "modulo": modulo,
                    "jogo": jogo
                })
            except (KeyError, ValueError, ImportError, AttributeError, TypeError) as erro:
                nome_provisorio = definicao.get("nome", "jogo sem nome")
                print(f"Aviso: '{nome_provisorio}' não foi incluído no catálogo: {erro}")

        if not self._jogos:
            raise RuntimeError("Não existe nenhum mini-jogo corretamente integrado.")

    def listar_jogos(self):
        return list(self._jogos)

    def procurar_jogo(self, identificador):
        for entrada in self._jogos:
            if entrada["id"] == identificador:
                return entrada
        return None
