# 📊 Analisador de Grafos

Implementação em Python dos algoritmos de **Caminhos Eulerianos**, **Caminhos Hamiltonianos** e **Componentes Conexas**, desenvolvida como atividade prática da disciplina de Teoria dos Grafos. O projeto conta com uma versão via Terminal (CLI) e uma Interface Web moderna.

---

## 📁 Estrutura do Projeto

```text
grafos/
├── app.py           # Servidor Web (Flask) - Interface Gráfica
├── main.py          # Ponto de entrada – menu interativo via terminal
├── grafo.py         # Classe Grafo com os três algoritmos matemáticos
├── leitor.py        # Leitura do grafo a partir de arquivo .txt
├── templates/
│   └── index.html   # Frontend da aplicação web (HTML/CSS/JS + vis.js)
├── exemplos/
│   ├── grafo1_euleriano.txt          # Ciclo Euleriano
│   ├── grafo2_caminho_euleriano.txt  # Caminho Euleriano
│   ├── grafo3_componentes.txt        # Múltiplas componentes conexas
│   └── grafo4_hamiltoniano.txt       # Grafo Hamiltoniano (K4)
└── README.md
```

---

## ✅ Dependências

- **Python 3.8+**
- **Flask** (Apenas para rodar a interface Web)

Para instalar o Flask, execute:
```bash
pip install flask
```

---

## ▶️ Como Executar

Você pode utilizar este projeto de duas maneiras:

### Opção 1: Interface Web (Recomendado)
Inicie o servidor Flask executando:
```bash
python app.py
```
Em seguida, abra o seu navegador e acesse: `http://127.0.0.1:5000/`. Lá você poderá colar os grafos ou utilizar os presets disponíveis visualizando os nós renderizados graficamente em tempo real.

### Opção 2: Terminal (CLI)
Execute o arquivo principal passando um arquivo de texto como argumento:
```bash
python main.py exemplos/grafo1_euleriano.txt
```
Após executar, um menu interativo será exibido no seu console.

---

## 📄 Formato do Arquivo de Entrada

```text
# Comentários começam com #
DIRECIONADO NAO        ← SIM ou NAO  (obrigatório, 1ª linha)
4 4                    ← num_vértices num_arestas
A B                    ← aresta entre A e B
B C
C D
D A
```

> **Obs.:** Os rótulos dos vértices podem ser letras ou números (ex: `A`, `B`, `1`, `2`). Vértices isolados podem ser declarados inserindo-os sozinhos em uma linha.

---

## 📌 Exemplos de Entrada e Saída

### Exemplo 1 – Ciclo Euleriano (`grafo1_euleriano.txt`)

**Entrada:**
```text
DIRECIONADO NAO
4 4
A B
B C
C D
D A
```

**Saída:**
```text
Grafo carregado: 4 vértices, 4 arestas (não-direcionado).

  COMPONENTES CONEXAS
  Total de componentes: 1
  Componente 1: { A, B, C, D }

  CAMINHO / CICLO EULERIANO
  Resultado: Ciclo Euleriano
  Caminho: B -> A -> D -> C -> B

  CAMINHO HAMILTONIANO
  Resultado: Caminho Hamiltoniano encontrado
  Caminho: A -> B -> C -> D
```

---

### Exemplo 2 – Múltiplas Componentes com Vértice Isolado (`grafo3_componentes.txt`)

**Entrada:**
```text
DIRECIONADO NAO
6 3
A B
B C
D E
F
```

**Saída:**
```text
  COMPONENTES CONEXAS
  Total de componentes: 3
  Componente 1: { A, B, C }
  Componente 2: { D, E }
  Componente 3: { F }

  CAMINHO / CICLO EULERIANO
  Resultado: Não existe caminho ou ciclo Euleriano neste grafo.
```

---

## 🔬 Algoritmos Implementados

| Funcionalidade        | Algoritmo            | Complexidade |
|-----------------------|----------------------|--------------|
| Componentes Conexas   | BFS (Busca em Largura) | O(V + E)   |
| Caminho Euleriano     | Hierholzer           | O(E)         |
| Caminho Hamiltoniano  | Backtracking         | O(V!)        |

---

## 📝 Observações

- O algoritmo Hamiltoniano usa **backtracking** e pode ser lento para grafos muito grandes (problema NP-completo).
- Grafos com **múltiplas componentes conexas** não possuem caminho Euleriano.
- Para grafos **direcionados**, use `DIRECIONADO SIM` no arquivo de entrada.