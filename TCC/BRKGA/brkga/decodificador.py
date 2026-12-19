from enum import unique

from algorithms.union_find import union_find


def calculate_fitness_(vertex_permutation, edge_permutation, pCTPwC):
    return calc_cost(vertex_permutation=vertex_permutation, edge_permutation=edge_permutation, pCTPwC=pCTPwC)


def decodifica(ch_vertice, ch_aresta, pCTPwC):
    edges, vertices = [], []

    for a, b in pCTPwC.f:  # valas
        edges.append((ch_aresta[len(edges)], (a, b)))

    for i in range(pCTPwC.n - 1):
        vertices.append((ch_vertice[i], i + 1))

    # assert (len(edges) == pCTPwC.m)
    # assert (pCTPwC.n == len(vertices) + 1)
    # assert (pCTPwC.n == len(ch_vertice) + 1)

    edges.sort(key=lambda tup: tup[0])
    vertices.sort(key=lambda tup: tup[0])

    edges_ok = [i for _, i in edges]
    vertices_ok = [i for _, i in vertices]

    return calc_cost(vertex_permutation=vertices_ok, edge_permutation=edges_ok, pCTPwC=pCTPwC)


def calc_cost(vertex_permutation, edge_permutation, pCTPwC):
    pri = [vertex_permutation[i] for i in range(pCTPwC.p)]
    sec = [vertex_permutation[i] for i in range(pCTPwC.p, pCTPwC.n - 1)]

    # for i in pri:
    #     if(i in sec):
    #         assert (i not in sec)

    # assert (len(vertex_permutation) + 1 == pCTPwC.n)
    # assert (len(pri) + len(sec) == len(vertex_permutation))
    return process(edge_permutation, pri, sec, pCTPwC)


'''
    remove as "folhas", que são vertices que estão sendo coberto por servidor
    e tem uma vala alocada para este desnecessariamente.  
'''


def remove_leafs(graph, is_server, pCTPwC):
    queue = []
    for i in range(1, pCTPwC.n):
        if len(graph[i]) == 1 and is_server[i] == 0:
            queue.append(i)

    while queue:
        u = queue.pop(0)
        aux = []
        for v in graph[u]:
            graph[v].remove(u)
            if len(graph[v]) == 1 and is_server[v] == 0:
                queue.append(v)
            aux.append(v)
        for v in aux:
            graph[u].remove(v)
    return graph


def calc_final_cost(graph, pCTPwC, is_server, pri):
    vis = [False for i in range(pCTPwC.n)]
    queue = []
    tot_cost = 0
    for i in pri:
        queue.append((i, 0))
        vis[i] = True

    vis[0] = True

    while queue:
        u, cost = queue.pop(0)
        if is_server[u] == 2:
            tot_cost += cost
        for v in graph[u]:
            if not vis[v]:
                vis[v] = True
                edge = (min(u, v), max(u, v))
                tot_cost += pCTPwC.f[edge]
                queue.append((v, cost + pCTPwC.c[edge]))  # cabo

    return tot_cost


def process(edges, pri, sec, pCTPwC):
    graph, uf = [[] for _ in range(pCTPwC.n)], union_find(pCTPwC.n)
    is_server = [-1 for _ in range(pCTPwC.n)]

    nao_cobertos = pCTPwC.n - 1

    # marca os primarios como primarios e cobre os vizinhos.
    for idx_pri in pri:
        if is_server[idx_pri] == -1:
            nao_cobertos -= 1
        is_server[idx_pri] = 1
        uf.joinSets(0, idx_pri)
        graph[0].append(idx_pri)
        nao_cobertos -= cover_vertices(idx_pri, is_server, pCTPwC)

    # na sequencia, marca os secundarios como secundarios e cobre os vizinhos.
    for idx_sec in sec:
        if nao_cobertos > 0:  # ate que todos estejam cobertos
            if is_server[idx_sec] == -1:
                nao_cobertos -= 1
            # assert (is_server[idx_sec] != 1)
            is_server[idx_sec] = 2  # obrigatoriamente será secundario
            nao_cobertos -= cover_vertices(idx_sec, is_server, pCTPwC)

    # assert (is_server[0] == -1)


    for a, b in edges:
        if not uf.isSameSet(a, b) and pCTPwC.f[(a, b)] > 0:
            uf.joinSets(a, b)
            graph[b].append(a)
            graph[a].append(b)

    # assert (sum(1 if is_server[i] == 1 else 0 for i in range(1, pCTPwC.n)) == pCTPwC.p)
    # assert (sum(1 if is_server[i] == -1 else 0 for i in range(0, pCTPwC.n)) == 1)

    return calc_final_cost(remove_leafs(graph, is_server, pCTPwC), pCTPwC, is_server, pri)


def cover_vertices(vtx, is_server, pCTPwC):
    covered = 0
    for j in range(1, pCTPwC.n):
        edge = (min(vtx, j), max(vtx, j))
        if edge in pCTPwC.z and pCTPwC.z[edge] == 1 and is_server[j] == -1:
            is_server[j] = 0
            covered += 1
    return covered
