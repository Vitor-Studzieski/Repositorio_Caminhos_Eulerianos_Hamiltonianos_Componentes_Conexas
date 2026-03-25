from grafo import Grafo


def ler_grafo_de_arquivo(caminho_arquivo):
    """
    Lê um grafo de um arquivo texto.

    Formato esperado do arquivo:
    -----------------------------------------------
    DIRECIONADO        <- 'SIM' ou 'NAO' (obrigatório, 1ª linha)
    5 6                <- num_vertices num_arestas   (2ª linha)
    A B                <- aresta entre A e B         (demais linhas)
    A C
    B C
    C D
    D E
    B E
    -----------------------------------------------
    Linhas que começam com '#' são comentários e são ignoradas.
    """
    grafo = None
    arestas_esperadas = 0
    arestas_lidas = 0
    direcionado = False
    cabecalho_lido = False

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if not linha or linha.startswith('#'):
                    continue

                partes = linha.split()

                # 1ª linha útil: DIRECIONADO SIM/NAO
                if grafo is None and not cabecalho_lido:
                    if partes[0].upper() in ('DIRECIONADO', 'DIRECTED'):
                        direcionado = partes[1].upper() in ('SIM', 'YES', 'TRUE', '1')
                        cabecalho_lido = True
                        continue

                # 2ª linha útil: num_vertices num_arestas
                if grafo is None:
                    arestas_esperadas = int(partes[1])
                    grafo = Grafo(direcionado=direcionado)
                    continue

                # Demais linhas: arestas
                if len(partes) >= 2:
                    u, v = partes[0], partes[1]
                    grafo.adicionar_aresta(u, v)
                    arestas_lidas += 1

    except FileNotFoundError:
        print(f"[ERRO] Arquivo '{caminho_arquivo}' não encontrado.")
        return None
    except Exception as e:
        print(f"[ERRO] Falha ao ler arquivo: {e}")
        return None

    if grafo is None:
        print("[ERRO] Arquivo vazio ou mal formatado.")
        return None

    print(f"Grafo carregado: {len(grafo.vertices)} vértices, "
          f"{arestas_lidas} arestas "
          f"({'direcionado' if direcionado else 'não-direcionado'}).")
    return grafo
