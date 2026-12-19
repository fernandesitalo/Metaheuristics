# import numpy as np

from algorithms.union_find import union_find
from brkga.decodificador import calculate_fitness_


def calculate_fitness(pCTPwC, vertex_permutation, edge_permuration):
    return calculate_fitness_(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=edge_permuration)


def calculate_fitness2(pCTPwC, vertex_permutation, tree):
    is_valid, list_edge = tree_is_valid(pCTPwC, tree)
    if is_valid:
        return calculate_fitness_(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=list_edge)
    else:
        return 1000000000


def tree_is_valid(pCTPwC, tree):
    uf = union_find(pCTPwC.n)
    list_edge = []
    for i in range(len(tree)):
        u = i
        v = tree[u]
        edge = (min(u, v), max(u, v))
        if edge in pCTPwC.f.keys() and not uf.isSameSet(u, v):
        # if edge in pCTPwC.f.keys():
            uf.joinSets(u, v)
            list_edge.append(edge)

    # is_valid = len(np.unique([uf.findSet(i) for i in range(pCTPwC.n)])) == 1
    return True, list_edge
