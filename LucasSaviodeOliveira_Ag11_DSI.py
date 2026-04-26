from colorama import init, Fore, Style

# Inicializa o colorama para compatibilidade multiplataforma
init(autoreset=True)

# Lista com os níveis do reservatório e suas situações
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]


def obter_cor(nivel):
    """
    Retorna a cor correspondente ao nível informado.
    
    Parâmetros:
        nivel (int): índice do nível de 0 a 4

    Retorna:
        str: código de cor do colorama
    """
    cores = [
        Fore.RED,     # Nível 1 - Muito baixo (crítico)
        Fore.YELLOW,  # Nível 2 - Baixo
        Fore.GREEN,   # Nível 3 - Médio
        Fore.CYAN,    # Nível 4 - Alto
        Fore.BLUE     # Nível 5 - Muito alto (alerta)
    ]
    return cores[nivel]


def exibir_status_reservatorio():
    """Exibe o status de todos os níveis do reservatório com cores correspondentes."""
    print("\n" + "=" * 45)
    print("   SISTEMA DE MONITORAMENTO DE RESERVATÓRIO")
    print("=" * 45)

    for i, mensagem in enumerate(niveis):
        cor = obter_cor(i)
        print(cor + f"  ▶  {mensagem}")

    # Restaura o estilo padrão do terminal
    print(Style.RESET_ALL)
    print("=" * 45)
    print("Monitoramento concluído.")
    print("=" * 45 + "\n")


# Execução principal
if __name__ == "__main__":
    exibir_status_reservatorio()
