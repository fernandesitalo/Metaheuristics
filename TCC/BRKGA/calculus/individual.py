from copy import deepcopy
from random import random, shuffle, randint

from calculus.calculo import calculate_fitness

class individual(object):
    vertex_permutation = None
    edge_permutation = None
    fitness = None

    def __init__(self, pCTPwC=None, vertex_permutation=None, edge_permutation=None):
        if vertex_permutation is None:
            permutation = [i + 1 for i in range(pCTPwC.n - 1)]
            shuffle(permutation)
            self.vertex_permutation = permutation
        else:
            self.vertex_permutation = vertex_permutation
        if edge_permutation is None:
            permutation = [i for i in pCTPwC.f.keys()]
            shuffle(permutation)
            self.edge_permutation = permutation
        else:
            self.edge_permutation = edge_permutation

    def get_fitness(self):
        return self.fitness

    def calc_fitness(self, pCTPwC):
        self.fitness = calculate_fitness(edge_permuration=self.edge_permutation,
                                         vertex_permutation=self.vertex_permutation, pCTPwC=pCTPwC)

    def local_search(self, pCTPwC):
        size_v = len(self.vertex_permutation)
        size_e = len(self.edge_permutation)
        i, j = randint(0, size_v-1), randint(0, size_v-1)

        if i > j:
            i, j = j, i
        vertex_permutation = deepcopy(self.vertex_permutation)
        vertex_permutation[i],vertex_permutation[j] = vertex_permutation[j],vertex_permutation[i]

        i, j = randint(0, size_e-1), randint(0, size_e-1)
        if i > j:
            i, j = j, i
        edge_permutation = deepcopy(self.edge_permutation)
        edge_permutation[i], edge_permutation[j] = edge_permutation[j], edge_permutation[i]
        # [:i] + self.edge_permutation[i: j][::-1] + self.edge_permutation[j:]

        return individual(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=edge_permutation)

    def local_search2(self, pCTPwC):
        size_v = len(self.vertex_permutation)
        size_e = len(self.edge_permutation)
        i, j = randint(0, size_v), randint(0, size_v)
        if i > j:
            i, j = j, i
        vertex_permutation = self.vertex_permutation[:i] + self.vertex_permutation[i: j][
                                                           ::-1] + self.vertex_permutation[j:]
        i, j = randint(0, size_e), randint(0, size_e)
        if i > j:
            i, j = j, i
        edge_permutation = self.edge_permutation[:i] + self.edge_permutation[i: j][::-1] + self.edge_permutation[j:]

        return individual(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=edge_permutation)

    def local_search3(self, pCTPwC):
        size_v = len(self.vertex_permutation)

        i, j = randint(0, pCTPwC.p), randint(pCTPwC.p, size_v-1)
        if i > j:
            i, j = j, i
        # vertex_permutation = self.vertex_permutation[:i] + self.vertex_permutation[i: j][
        #                                                    ::-1] + self.vertex_permutation[j:]
        vertex_permutation = deepcopy(self.vertex_permutation)
        vertex_permutation[i], vertex_permutation[j] = vertex_permutation[j],vertex_permutation[i]
        edge_permutation = self.edge_permutation

        return individual(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=edge_permutation)

    def local_search4(self, pCTPwC):
        size_e = len(self.edge_permutation)

        i, j = randint(0, size_e-1), randint(0, size_e-1)
        if i > j:
            i, j = j, i
        # edge_permutation = self.edge_permutation[:i] + self.edge_permutation[i: j][
        #                                                    ::-1] + self.edge_permutation[j:]

        edge_permutation = deepcopy(self.edge_permutation)
        edge_permutation[i], edge_permutation[j] = edge_permutation[j], edge_permutation[i]

        vertex_permutation = self.vertex_permutation
        return individual(pCTPwC=pCTPwC, vertex_permutation=vertex_permutation, edge_permutation=edge_permutation)
