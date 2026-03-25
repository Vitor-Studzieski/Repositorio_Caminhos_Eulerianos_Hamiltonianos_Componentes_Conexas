# 📊 Analisador de Grafos

Implementação em Python dos algoritmos de **Caminhos Eulerianos**, **Caminhos Hamiltonianos** e **Componentes Conexas**, desenvolvida como atividade prática da disciplina de Teoria dos Grafos.

---

## 📁 Estrutura do Projeto

```
grafos/
├── main.py          # Ponto de entrada – menu interativo
├── grafo.py         # Classe Grafo com os três algoritmos
├── leitor.py        # Leitura do grafo a partir de arquivo .txt
├── exemplos/
│   ├── grafo1_euleriano.txt          # Ciclo Euleriano
│   ├── grafo2_caminho_euleriano.txt  # Caminho Euleriano
│   ├── grafo3_componentes.txt        # Múltiplas componentes conexas
│   └── grafo4_hamiltoniano.txt       # Grafo Hamiltoniano (K4)
└── README.md
```

---

## ✅ Dependências

- **Python 3.8+** (sem bibliotecas externas — usa apenas módulos da biblioteca padrão)

Para verificar sua versão:
```bash
python --version
```

---

## ▶️ Como Executar

```bash
python main.py <caminho_do_arquivo>
```

**Exemplos:**
```bash
python main.py exemplos/grafo1_euleriano.txt
python main.py exemplos/grafo2_caminho_euleriano.txt
python main.py exemplos/grafo3_componentes.txt
python main.py exemplos/grafo4_hamiltoniano.txt
```

Após executar, um menu interativo será exibido:

```
=======================================================
  MENU PRINCIPAL
=======================================================
  [1] Componentes Conexas
  [2] Caminho / Ciclo Euleriano
  [3] Caminho Hamiltoniano
  [4] Executar todas as análises
  [0] Sair
=======================================================
```

---

## 📄 Formato do Arquivo de Entrada

```
# Comentários começam com #
DIRECIONADO NAO        ← SIM ou NAO  (obrigatório, 1ª linha)
4 4                    ← num_vértices num_arestas
A B                    ← aresta entre A e B
B C
C D
D A
```

> **Obs.:** Os rótulos dos vértices podem ser letras ou números (ex: `A`, `B`, `1`, `2`).

---

## 📌 Exemplos de Entrada e Saída

### Exemplo 1 – Ciclo Euleriano (`grafo1_euleriano.txt`)

**Entrada:**
```
DIRECIONADO NAO
4 4
A B
B C
C D
D A
```

**Saída:**
```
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

### Exemplo 2 – Caminho Euleriano (`grafo2_caminho_euleriano.txt`)

**Entrada:**
```
DIRECIONADO NAO
4 5
A B
A C
B C
B D
C D
```

**Saída:**
```
  CAMINHO / CICLO EULERIANO
  Resultado: Caminho Euleriano
  Caminho: B -> A -> C -> B -> D -> C
```

---

### Exemplo 3 – Múltiplas Componentes (`grafo3_componentes.txt`)

**Entrada:**
```
DIRECIONADO NAO
6 3
A B
B C
D E
```

**Saída:**
```
  COMPONENTES CONEXAS
  Total de componentes: 2
  Componente 1: { A, B, C }
  Componente 2: { D, E }

  CAMINHO / CICLO EULERIANO
  Resultado: Não existe caminho ou ciclo Euleriano neste grafo.
```

---

### Exemplo 4 – Hamiltoniano (`grafo4_hamiltoniano.txt`)

**Entrada:**
```
DIRECIONADO NAO
4 6
A B
A C
A D
B C
B D
C D
```

**Saída:**
```
  CAMINHO HAMILTONIANO
  Resultado: Caminho Hamiltoniano encontrado
  Caminho: A -> B -> C -> D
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
