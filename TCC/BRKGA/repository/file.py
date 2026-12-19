from collections import namedtuple

instance = namedtuple("instance", "r p n m f c y z")
# r raio de cobertura
# p qtd de servidores primarios
# n qtd de vertices
# m qtd de arestas
# f[(i,j)] custo das trincheitas
# c[(i,j)] custo dos cabos
# y[i]      se o i-esimo vertice é um servidor
# z[(i,j)]
COST_SERVER = 0

# PATH = 'data_base/{}'  # para rodar pelo pycharm

PATH = 'metaheuristica-tcc-BRKGA/data_base/{}'  # para rodar pelo terminal

'''	retorna o numero tipo float lido. '''


def read_float(arq):
    return float(arq.readline())


def read_file_edges(filename, r):
    arq = open(PATH.format(filename), "r")
    n = int(arq.readline())

    # distancias entre os vertices
    dist = {}
    for u in range(1, n + 1):  # range(3) is 0 1 2 .: range(1,n+1) is 1,2,...,n
        for v in range(1, n + 1):
            dist_uv = read_float(arq)
            if dist_uv > 0:
                dist[(u, v)] = dist_uv

    # cost of trenchs
    f = {}
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            cost_trench = read_float(arq)
            if cost_trench > 0:  # vala com custo negativo significa que ela n existe
                f[(min(u, v), max(u, v))] = cost_trench

    # cost of cables
    cable = {}
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            cost_cable = read_float(arq)
            if cost_cable > 0:  # cabo com custo negativo significa que ele n existe
                cable[(u, v)] = cost_cable

    # se o cliente i vai portar um servidor
    y = {(i): COST_SERVER for i in range(1, n)}

    # por definicao o custo da vala e a distancia entre i e j
    is_covered = lambda i, j: 1 if (i == j or ((i, j) in dist) and dist[(i, j)] <= r) else 0

    # se o servidor em i alcanca o cliente j
    z = {(i, j): is_covered(i, j) for i in range(1, n) for j in range(1, n)}

    p = round(((n - 1) * 5) / 100)

    m = sum([1 if (a and b) else 0 for a, b in f])

    n = n + 1  # adição do nó zero

    return instance(n=n, m=m, r=r, p=p, f=f, c=cable, z=z, y=y)
