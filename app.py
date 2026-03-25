from flask import Flask, render_template, request, jsonify
from grafo import Grafo

app = Flask(__name__)


def parse_grafo_texto(texto):
    """Converte texto do editor em objeto Grafo."""
    direcionado = False
    grafo = None
    cabecalho_lido = False
    arestas = []

    for linha in texto.strip().splitlines():
        linha = linha.strip()
        if not linha or linha.startswith('#'):
            continue

        partes = linha.split()

        if not cabecalho_lido and partes[0].upper() in ('DIRECIONADO', 'DIRECTED'):
            direcionado = partes[1].upper() in ('SIM', 'YES', 'TRUE', '1')
            cabecalho_lido = True
            continue

        if grafo is None:
            grafo = Grafo(direcionado=direcionado)
            continue

        if len(partes) >= 2:
            arestas.append((partes[0], partes[1]))

    if grafo is None:
        grafo = Grafo(direcionado=False)

    for u, v in arestas:
        grafo.adicionar_aresta(u, v)

    return grafo, arestas


def grafo_para_vis(grafo, arestas_raw, caminho_destacado=None):
    """Gera nodes/edges para vis.js, destacando caminho se fornecido."""
    vertices = sorted(grafo.vertices)
    nodes = []
    edges = []

    caminho_set = set()
    caminho_edges = set()
    if caminho_destacado and len(caminho_destacado) > 1:
        for v in caminho_destacado:
            caminho_set.add(str(v))
        for i in range(len(caminho_destacado) - 1):
            a, b = str(caminho_destacado[i]), str(caminho_destacado[i+1])
            caminho_edges.add((a, b))
            caminho_edges.add((b, a))

    for v in vertices:
        nodes.append({
            "id": str(v),
            "label": str(v),
            "highlight": str(v) in caminho_set
        })

    seen = set()
    for idx, (u, v) in enumerate(arestas_raw):
        key = (str(u), str(v)) if grafo.direcionado else tuple(sorted([str(u), str(v)]))
        if key in seen:
            continue
        seen.add(key)
        highlighted = (str(u), str(v)) in caminho_edges
        edges.append({
            "id": idx,
            "from": str(u),
            "to": str(v),
            "highlight": highlighted,
            "arrows": "to" if grafo.direcionado else ""
        })

    return nodes, edges


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analisar', methods=['POST'])
def analisar():
    data = request.get_json()
    texto = data.get('grafo_texto', '')
    algoritmo = data.get('algoritmo', 'todos')

    try:
        grafo, arestas_raw = parse_grafo_texto(texto)
    except Exception as e:
        return jsonify({"erro": f"Erro ao interpretar o grafo: {str(e)}"}), 400

    if not grafo.vertices:
        return jsonify({"erro": "Nenhum vértice encontrado. Verifique o formato do grafo."}), 400

    resultado = {
        "vertices": sorted(str(v) for v in grafo.vertices),
        "num_vertices": len(grafo.vertices),
        "num_arestas": len(arestas_raw),
        "direcionado": grafo.direcionado,
        "componentes": None,
        "euleriano": None,
        "hamiltoniano": None,
        "caminho_destacado": None,
    }

    caminho_destacado = None

    if algoritmo in ('componentes', 'todos'):
        comps = grafo.componentes_conexas()
        resultado["componentes"] = [[str(v) for v in c] for c in comps]

    if algoritmo in ('euleriano', 'todos'):
        caminho, msg = grafo.caminho_euleriano()
        resultado["euleriano"] = {
            "mensagem": msg,
            "caminho": [str(v) for v in caminho] if caminho else None
        }
        if caminho:
            caminho_destacado = caminho

    if algoritmo in ('hamiltoniano', 'todos'):
        caminho_h, msg_h = grafo.caminho_hamiltoniano()
        resultado["hamiltoniano"] = {
            "mensagem": msg_h,
            "caminho": [str(v) for v in caminho_h] if caminho_h else None
        }
        if caminho_h and not caminho_destacado:
            caminho_destacado = caminho_h

    nodes, edges = grafo_para_vis(grafo, arestas_raw, caminho_destacado)
    resultado["nodes"] = nodes
    resultado["edges"] = edges

    return jsonify(resultado)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
