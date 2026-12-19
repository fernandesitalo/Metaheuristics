from random import random, shuffle

from calculus.calculo import calculate_fitness


class individual_(object):
    vertex_permutation = None
    fitness = None

    def __init__(self, size, permutation):
        if permutation is None:
            a = [i+1 for i in range(size)]
            shuffle(a)
            self.vertex_permutation = a
        else:
            self.vertex_permutation = permutation

    def get_fitness(self):
        return self.fitness

    # vertex_permuration, edge_permuration
    def calc_fitness(self, edge_permutation, pCTPwC):
        self.fitness = calculate_fitness(edge_permuration=edge_permutation,vertex_permutation=self.vertex_permutation,pCTPwC=pCTPwC)
