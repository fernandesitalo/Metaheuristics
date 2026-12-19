import copy
from random import shuffle
from calculus.individual import individual


class VariableNeighbourhoodSearch(object):
    def __init__(self, pCTPwC, _r):
        self.pCTPwC = pCTPwC
        self.current = individual(pCTPwC=pCTPwC)
        self.best = copy.deepcopy(self.current)
        self._r = _r

    def execute(self):
        current = self.gen_sol_initial()
        current.calc_fitness(self.pCTPwC)
        self.best = copy.deepcopy(current)
        r = self._r
        k = 1
        while r > k:
            current = self.search(current, current.local_search(self.pCTPwC))
            current = self.search(current, current.local_search2(self.pCTPwC))
            current = self.search(current, current.local_search3(self.pCTPwC))
            current = self.search(current, current.local_search4(self.pCTPwC))
            if current.fitness < self.best.fitness:
                k = 1
                self.best = copy.deepcopy(current)
            else:
                k += 1
        return self.best.fitness

    def gen_sol_initial(self):
        edges = []
        for a, b in self.pCTPwC.f:  # valas
            edges.append((self.pCTPwC.f[(a, b)] + self.pCTPwC.c[(a, b)], (a, b)))
        permutation = [i + 1 for i in range(self.pCTPwC.n - 1)]
        shuffle(permutation)
        edges.sort(key=lambda tup: tup[0])
        edges_ok = [i for _, i in edges]
        return individual(pCTPwC=self.pCTPwC, vertex_permutation=permutation, edge_permutation=edges_ok)

    def search(self, current, other):
        other.calc_fitness(self.pCTPwC)
        if other.fitness < current.fitness:
            return other
        return current