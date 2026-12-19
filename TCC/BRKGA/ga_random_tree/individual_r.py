from random import shuffle, randint

from calculus.calculo import calculate_fitness2


class individual_r(object):
    # vertex_permutation = None
    # tree = None
    # fitness = None

    def __init__(self, pCTPwC, vertex_permutation=None, tree=None):
        if vertex_permutation is None:
            permutation = [i + 1 for i in range(pCTPwC.n-1)]
            shuffle(permutation)
            self.vertex_permutation = permutation
        else:
            self.vertex_permutation = vertex_permutation
        if tree is None:
            tree = [randint(1, pCTPwC.n-1) for i in range(pCTPwC.n-1)]
            self.tree = tree
        else:
            self.tree = tree
        self.fitness = None

    def get_fitness(self):
        return self.fitness

    def calc_fitness(self, pCTPwC):
        self.fitness = calculate_fitness2(tree=self.tree,
                                         vertex_permutation=self.vertex_permutation, pCTPwC=pCTPwC)
