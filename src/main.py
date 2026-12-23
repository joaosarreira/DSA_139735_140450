import datetime

from catalogo import CatalogoJogos
from gestor_jogadores import GestorJogadores
from gestor_partidas import GestorPartidas
from partida import Partida


class Arcade:
    """Aplicação principal: gere menus, jogadores, resultados e navegação."""

    def __init__(self):
        self._gestor_jogadores = GestorJogadores()
        self._gestor_partidas = GestorPartidas()
        self._catalogo = CatalogoJogos()
        self._jogador_ativo = None

    @staticmethod
    def _titulo(texto, detalhe=None):
        print(f"\n{'═' * 54}")
        print(f"  {texto.upper()}")
        if detalhe:
            print(f"  {detalhe}")
        print(f"{'─' * 54}")

    @staticmethod
    def _opcao(numero, texto, descricao=None):
        linha = f"  [{numero}]  {texto}"
        if descricao:
            linha += f" — {descricao}"
        print(linha)

    @staticmethod
    def _confirmacao(pergunta):
        resposta = input(pergunta).strip().casefold()
        while resposta not in ("s", "n"):
            print("Responde com 's' (sim) ou 'n' (não).")
            resposta = input(pergunta).strip().casefold()
        return resposta == "s"

    def iniciar(self):
        print("\n" + "╔" + "═" * 52 + "╗")
        print("║" + "ARCADE · SALA DE JOGOS".center(52) + "║")
        print("║" + "Diversão à tua maneira".center(52) + "║")
        print("╚" + "═" * 52 + "╝")

        continuar = True
        while continuar:
            if self._jogador_ativo is None:
                continuar = self.menu_identificacao()
            else:
                continuar = self.menu_principal()

        self._atualizar_ultima_utilizacao()
        print("\nObrigado por jogares no Arcade. Até à próxima!")

    def menu_identificacao(self):
        self._titulo("Bem-vindo/a", "Entra na tua conta ou cria um novo perfil")
        self._opcao("1", "Entrar", "já tenho uma conta")
        self._opcao("2", "Criar jogador", "começar uma nova aventura")
        self._opcao("0", "Sair")
        opcao = input("\n  A tua escolha › ").strip()

        if opcao == "1":
            username = input("Username: ").strip()
            jogador = self._gestor_jogadores.procurar_jogador(username)
            if jogador is None:
                print("Não existe nenhum jogador com esse username.")
                return True

            self._jogador_ativo = jogador
            self._jogador_ativo.set_ultima_utilizacao(datetime.datetime.now())
            self._gestor_jogadores.guardar_jogadores()
            print(f"Bem-vindo/a, {jogador.get_nome_apresentacao()}!")
            return True

        if opcao == "2":
            username = input("Escolhe um username: ").strip()
            nome = input("Nome de apresentação: ").strip()
            try:
                jogador = self._gestor_jogadores.adicionar_jogador(username, nome)
                self._jogador_ativo = jogador
                print(f"Conta criada. Bem-vindo/a, {jogador.get_nome_apresentacao()}!")
            except ValueError as erro:
                print(f"Não foi possível criar a conta: {erro}")
            except RuntimeError as erro:
                print(f"Erro de armazenamento: {erro}")
            return True

        if opcao == "0":
            return False

        print("\n  Opção inválida. Escolhe 1, 2 ou 0.")
        return True

    def menu_principal(self):
        nome = self._jogador_ativo.get_nome_apresentacao()
        self._titulo("Menu principal", f"A jogar como {nome}")
        self._opcao("1", "Jogar", "escolher um mini-jogo")
        self._opcao("2", "Histórico", "consultar as tuas partidas")
        self._opcao("3", "Estatísticas", "ver o teu desempenho")
        self._opcao("4", "Rankings", "comparar pontuações")
        self._opcao("5", "Gerir perfil", "consultar ou alterar os teus dados")
        self._opcao("6", "Mudar de jogador")
        self._opcao("0", "Sair")
        opcao = input("\n  A tua escolha › ").strip()

        if opcao == "1":
            self.menu_jogos()
        elif opcao == "2":
            self.consultar_historico()
        elif opcao == "3":
            self.consultar_estatisticas()
        elif opcao == "4":
            self.consultar_rankings()
        elif opcao == "5":
            self.gerir_perfil()
        elif opcao == "6":
            self._atualizar_ultima_utilizacao()
            self._jogador_ativo = None
            print("Sessão terminada. Podes selecionar outro jogador.")
        elif opcao == "0":
            return False
        else:
            print("\n  Opção inválida. Tenta novamente.")
        return True

    def menu_jogos(self):
        jogos = self._catalogo.listar_jogos()
        self._titulo("Jogos disponíveis", "Escolhe o que queres jogar")
        for indice, entrada in enumerate(jogos, start=1):
            self._opcao(indice, entrada["nome"], entrada["descricao"])
        self._opcao("0", "Voltar ao menu")

        opcao = input("\n  Jogo › ").strip()
        if opcao == "0":
            return
        try:
            indice = int(opcao) - 1
            if indice < 0 or indice >= len(jogos):
                print("\n  Esse jogo não existe.")
                return
        except ValueError:
            print("\n  Introduz um número válido.")
            return

        entrada = jogos[indice]
        jogo = entrada["jogo"]
        self._titulo(jogo.get_nome(), "Como jogar")
        print("  " + jogo.get_instrucoes().replace("\n", "\n  "))
        if not self._confirmacao("\n  Preparado/a? [s/n] › "):
            return

        jogar_novamente = True
        while jogar_novamente:
            try:
                pontuacao = jogo.jogar()
                if not isinstance(pontuacao, (int, float)) or isinstance(pontuacao, bool) or pontuacao < 0:
                    raise ValueError("O jogo devolveu uma pontuação inválida.")

                partida = Partida(
                    self._jogador_ativo.get_username(),
                    jogo.get_nome(),
                    pontuacao
                )
                self._gestor_partidas.registar_partida(partida)
                print("Resultado guardado com sucesso.")
            except (RuntimeError, ValueError) as erro:
                print(f"Não foi possível concluir/registar a partida: {erro}")
                return

            jogar_novamente = self._confirmacao("\n  Queres jogar novamente? [s/n] › ")

    def consultar_historico(self):
        self._titulo("Histórico de partidas", "Revê os teus resultados")
        self._opcao("1", "Todas as partidas")
        self._opcao("2", "Filtrar por jogo")
        self._opcao("0", "Voltar")
        opcao = input("\n  A tua escolha › ").strip()

        if opcao == "0":
            return
        if opcao == "1":
            partidas = self._gestor_partidas.listar_partidas(
                username=self._jogador_ativo.get_username()
            )
        elif opcao == "2":
            self._listar_nomes_jogos()
            nome_jogo = input("Nome do jogo (como aparece na lista): ").strip()
            partidas = self._gestor_partidas.listar_partidas(
                username=self._jogador_ativo.get_username(),
                nome_jogo=nome_jogo
            )
        else:
            print("\n  Opção inválida.")
            return

        if not partidas:
            print("\n  Ainda não há partidas para apresentar.")
            return

        print(f"\n  {len(partidas)} partida(s) encontrada(s)\n")
        print("  #   DATA / HORA          JOGO                         PONTUAÇÃO")
        print("  " + "─" * 72)
        for indice, partida in enumerate(partidas, start=1):
            data = partida.get_data_partida().strftime("%d/%m/%Y %H:%M")
            print(
                f"  {indice:>2}  {data:<19}  "
                f"{partida.get_nome_jogo():<28}  {partida.get_pontuacao():>8.1f}"
            )

    def consultar_estatisticas(self):
        username = self._jogador_ativo.get_username()
        partidas = self._gestor_partidas.listar_partidas(username=username)
        self._titulo("Estatísticas", f"Desempenho de {self._jogador_ativo.get_nome_apresentacao()}")

        if not partidas:
            print("Ainda não tens partidas registadas. Experimenta um jogo!")
            return

        pontuacoes = [partida.get_pontuacao() for partida in partidas]
        total = sum(pontuacoes)
        media = total / len(pontuacoes)
        melhor = max(pontuacoes)
        print(f"  Partidas realizadas : {len(partidas)}")
        print(f"  Pontuação acumulada : {total:.1f}")
        print(f"  Pontuação média     : {media:.1f}")
        print(f"  Melhor pontuação    : {melhor:.1f}")

        nomes = sorted({partida.get_nome_jogo() for partida in partidas}, key=str.casefold)
        print("\n  Desempenho por jogo")
        print("  " + "─" * 58)
        for nome_jogo in nomes:
            resultados = [p.get_pontuacao() for p in partidas
                          if p.get_nome_jogo().casefold() == nome_jogo.casefold()]
            print(
                f"  {nome_jogo:<28} {len(resultados):>3} partida(s) "
                f"| média {sum(resultados) / len(resultados):>5.1f} "
                f"| máximo {max(resultados):>5.1f}"
            )

    def consultar_rankings(self):
        self._titulo("Rankings", "Pontuação acumulada por jogador")
        self._opcao("1", "Ranking geral")
        self._opcao("2", "Ranking por jogo")
        self._opcao("0", "Voltar")
        opcao = input("\n  A tua escolha › ").strip()

        if opcao == "0":
            return
        nome_jogo = None
        if opcao == "2":
            self._listar_nomes_jogos()
            nome_jogo = input("Nome do jogo: ").strip()
            if not any(entrada["nome"].casefold() == nome_jogo.casefold()
                       for entrada in self._catalogo.listar_jogos()):
                print("Esse jogo não existe no catálogo.")
                return
        elif opcao != "1":
            print("Opção inválida.")
            return

        linhas = []
        for jogador in self._gestor_jogadores.listar_jogadores():
            partidas = self._gestor_partidas.listar_partidas(
                username=jogador.get_username(), nome_jogo=nome_jogo
            )
            if partidas:
                total = sum(partida.get_pontuacao() for partida in partidas)
                melhor = max(partida.get_pontuacao() for partida in partidas)
                linhas.append({
                    "nome": jogador.get_nome_apresentacao(),
                    "username": jogador.get_username(),
                    "total": total,
                    "partidas": len(partidas),
                    "melhor": melhor
                })

        linhas.sort(key=lambda linha: (-linha["total"], -linha["partidas"], linha["username"].casefold()))
        subtitulo = f"Jogo: {nome_jogo}" if nome_jogo else "Todos os jogos"
        self._titulo("Tabela classificativa", subtitulo)
        if not linhas:
            print("Ainda não existem resultados para este ranking.")
            return

        print("  POS  JOGADOR                  PONTOS       PARTIDAS   MELHOR")
        print("  " + "─" * 66)
        for posicao, linha in enumerate(linhas, start=1):
            print(
                f"  {posicao:>3}  {linha['nome'][:24]:<24} "
                f"{linha['total']:>9.1f}  {linha['partidas']:>9}  {linha['melhor']:>8.1f}"
            )

    def _listar_nomes_jogos(self):
        print("\n  Jogos disponíveis:")
        for entrada in self._catalogo.listar_jogos():
            print(f"  - {entrada['nome']}")

    def gerir_perfil(self):
        self._titulo("O teu perfil", "Os teus dados de jogador")
        jogador = self._jogador_ativo
        print(f"  Nome               {jogador.get_nome_apresentacao()}")
        print(f"  Username           @{jogador.get_username()}")
        print(f"  Conta criada       {jogador.get_data_criacao().strftime('%d/%m/%Y %H:%M')}")
        print(f"  Última visita      {jogador.get_ultima_utilizacao().strftime('%d/%m/%Y %H:%M')}")
        novo_nome = input("\n  Novo nome (Enter para manter) › ").strip()

        if not novo_nome:
            print("Não foram efetuadas alterações.")
            return
        nome_anterior = jogador.get_nome_apresentacao()
        try:
            jogador.set_nome_apresentacao(novo_nome)
            self._gestor_jogadores.guardar_jogadores()
            print("Perfil atualizado com sucesso.")
        except (ValueError, RuntimeError) as erro:
            jogador.set_nome_apresentacao(nome_anterior)
            print(f"Não foi possível atualizar o perfil: {erro}")

    def _atualizar_ultima_utilizacao(self):
        if self._jogador_ativo is not None:
            self._jogador_ativo.set_ultima_utilizacao(datetime.datetime.now())
            self._gestor_jogadores.guardar_jogadores()


if __name__ == "__main__":
    try:
        aplicacao = Arcade()
        aplicacao.iniciar()
    except (RuntimeError, OSError) as erro:
        print(f"Não foi possível iniciar o Arcade: {erro}")
    except KeyboardInterrupt:
        print("\nAplicação interrompida pelo utilizador.")
