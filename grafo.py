from collections import defaultdict, deque
import copy


class Grafo:
    def __init__(self, direcionado=False):
        self.adj = defaultdict(list)
        self.direcionado = direcionado
        self.vertices = set()

    def adicionar_aresta(self, u, v):
        self.vertices.add(u)
        self.vertices.add(v)
        self.adj[u].append(v)
        if not self.direcionado:
            self.adj[v].append(u)

    # ------------------------------------------------------------------ #
    #  COMPONENTES CONEXAS (BFS)                                           #
    # ------------------------------------------------------------------ #
    def componentes_conexas(self):
        """Identifica todas as componentes conexas usando BFS."""
        visitado = set()
        componentes = []

        for v in sorted(self.vertices):
            if v not in visitado:
                componente = []
                fila = deque([v])
                visitado.add(v)
                while fila:
                    no = fila.popleft()
                    componente.append(no)
                    for viz in sorted(self.adj[no]):
                        if viz not in visitado:
                            visitado.add(viz)
                            fila.append(viz)
                componentes.append(sorted(componente))

        return componentes

    # ------------------------------------------------------------------ #
    #  CAMINHO EULERIANO (Algoritmo de Hierholzer)                         #
    # ------------------------------------------------------------------ #
    def _graus(self):
        grau_entrada = defaultdict(int)
        grau_saida = defaultdict(int)
        for u in self.vertices:
            grau_saida[u] = len(self.adj[u])
            for v in self.adj[u]:
                grau_entrada[v] += 1
        return grau_entrada, grau_saida

    def verificar_euleriano(self):
        """
        Retorna (tipo, vertice_inicio) onde tipo pode ser:
        'ciclo', 'caminho' ou None.
        """
        # Grafo deve ser conexo (ignorando vértices isolados)
        comps = self.componentes_conexas()
        comps_nao_isoladas = [c for c in comps if any(self.adj[v] for v in c)]
        if len(comps_nao_isoladas) > 1:
            return None, None

        if self.direcionado:
            grau_ent, grau_sai = self._graus()
            inicio = fim = None
            for v in self.vertices:
                diff = grau_sai[v] - grau_ent[v]
                if diff == 1:
                    if inicio is not None:
                        return None, None
                    inicio = v
                elif diff == -1:
                    if fim is not None:
                        return None, None
                    fim = v
                elif diff != 0:
                    return None, None
            if inicio is None:
                return 'ciclo', next(iter(self.vertices))
            return 'caminho', inicio
        else:
            impares = [v for v in self.vertices if len(self.adj[v]) % 2 != 0]
            if len(impares) == 0:
                return 'ciclo', next(iter(self.vertices))
            elif len(impares) == 2:
                return 'caminho', impares[0]
            return None, None

    def caminho_euleriano(self):
        """Gera o caminho/ciclo euleriano usando Hierholzer."""
        tipo, inicio = self.verificar_euleriano()
        if tipo is None:
            return None, "Não existe caminho ou ciclo Euleriano neste grafo."

        # Copia das listas de adjacência (para consumir as arestas)
        adj_copia = {v: list(self.adj[v]) for v in self.vertices}

        pilha = [inicio]
        caminho = []

        while pilha:
            v = pilha[-1]
            if adj_copia[v]:
                u = adj_copia[v].pop(0)
                if not self.direcionado:
                    adj_copia[u].remove(v)
                pilha.append(u)
            else:
                caminho.append(pilha.pop())

        caminho.reverse()
        descricao = "Ciclo Euleriano" if tipo == 'ciclo' else "Caminho Euleriano"
        return caminho, descricao

    # ------------------------------------------------------------------ #
    #  CAMINHO HAMILTONIANO (Backtracking)                                 #
    # ------------------------------------------------------------------ #
    def caminho_hamiltoniano(self):
        """Encontra um caminho hamiltoniano usando backtracking."""
        n = len(self.vertices)
        vertices_list = sorted(self.vertices)

        def backtrack(v, visitado, caminho):
            if len(caminho) == n:
                return caminho[:]
            for viz in self.adj[v]:
                if viz not in visitado:
                    visitado.add(viz)
                    caminho.append(viz)
                    resultado = backtrack(viz, visitado, caminho)
                    if resultado:
                        return resultado
                    caminho.pop()
                    visitado.remove(viz)
            return None

        for inicio in vertices_list:
            visitado = {inicio}
            resultado = backtrack(inicio, visitado, [inicio])
            if resultado:
                return resultado, "Caminho Hamiltoniano encontrado"

        return None, "Não existe Caminho Hamiltoniano neste grafo."
