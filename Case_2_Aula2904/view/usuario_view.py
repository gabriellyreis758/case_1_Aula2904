class UsuarioView:
    
    def mostrar_menu(self):
        """Exibe um menu estilizado e limpo."""
        print(f"\n{' SISTEMA DE USUÁRIOS ':=^30}")
        print(" [1] Novo Cadastro")
        print(" [2] Listar Todos")
        print(" [0] Encerrar")
        print("=" * 30)

    def obter_dados_usuario(self):
        """Solicita os dados com um visual mais amigável."""
        print("\n--- Cadastro de Usuário ---")
        nome = input(" > Nome Completo: ").strip().title()
        email = input(" > E-mail: ").strip().lower()
        return nome, email

    def mostrar_usuarios(self, usuarios):
        """Exibe os usuários em formato de tabela simples."""
        if not usuarios:
            print("\n[!] Nenhum usuário cadastrado até o momento.")
            return

        print(f"\n{'ID':<4} | {'NOME':<20} | {'EMAIL'}")
        print("-" * 50)
        
        for u in usuarios:
            # Garante que o texto não quebre o alinhamento da tabela
            nome_exibicao = (u.nome[:17] + '..') if len(u.nome) > 18 else u.nome
            print(f"{u.id:<4} | {nome_exibicao:<20} | {u.email}")
        
        print("-" * 50)

    def mostrar_mensagem(self, mensagem):
        """Centraliza as mensagens de feedback do sistema."""
        print(f"\n>>> {mensagem}")