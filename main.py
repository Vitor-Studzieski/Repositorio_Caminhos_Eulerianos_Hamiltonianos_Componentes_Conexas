import sys
from leitor import ler_grafo_de_arquivo


def separador(titulo=""):
    print("\n" + "=" * 55)
    if titulo:
        print(f"  {titulo}")
        print("=" * 55)


def exibir_caminho(caminho, separador_seta=" -> "):
    return separador_seta.join(str(v) for v in caminho)


def menu_principal(grafo):
    opcoes = {
        "1": "Componentes Conexas",
        "2": "Caminho / Ciclo Euleriano",
        "3": "Caminho Hamiltoniano",
        "4": "Executar todas as análises",
        "0": "Sair",
    }

    while True:
        separador("MENU PRINCIPAL")
        for chave, descricao in opcoes.items():
            print(f"  [{chave}] {descricao}")
        print("=" * 55)
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            print("\nEncerrando. Até mais!\n")
            break

        elif escolha in ("1", "4"):
            separador("COMPONENTES CONEXAS")
            componentes = grafo.componentes_conexas()
            print(f"  Total de componentes: {len(componentes)}\n")
            for i, comp in enumerate(componentes, 1):
                print(f"  Componente {i}: {{ {', '.join(str(v) for v in comp)} }}")

        if escolha in ("2", "4"):
            separador("CAMINHO / CICLO EULERIANO")
            caminho, msg = grafo.caminho_euleriano()
            print(f"  Resultado: {msg}")
            if caminho:
                print(f"  Caminho: {exibir_caminho(caminho)}")

        if escolha in ("3", "4"):
            separador("CAMINHO HAMILTONIANO")
            caminho, msg = grafo.caminho_hamiltoniano()
            print(f"  Resultado: {msg}")
            if caminho:
                print(f"  Caminho: {exibir_caminho(caminho)}")

        if escolha not in opcoes:
            print("\n  [!] Opção inválida. Tente novamente.")


def main():
    separador("ANALISADOR DE GRAFOS")
    print("  Caminhos Eulerianos, Hamiltonianos e")
    print("  Componentes Conexas")

    if len(sys.argv) < 2:
        print("\n  Uso: python main.py <arquivo_grafo.txt>")
        print("  Exemplo: python main.py exemplos/grafo1.txt\n")
        sys.exit(1)

    arquivo = sys.argv[1]
    print(f"\n  Lendo arquivo: {arquivo}")

    grafo = ler_grafo_de_arquivo(arquivo)
    if grafo is None:
        sys.exit(1)

    menu_principal(grafo)


if __name__ == "__main__":
    main()
