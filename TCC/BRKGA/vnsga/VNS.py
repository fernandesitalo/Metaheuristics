import copy
from random import shuffle, random, randint

from vnsga.GA_ import GA

class VNS(object):
    def __init__(self, nIter, pCTPwC):
        self.nIter = nIter
        self.current_solution = None
        self.pCTPwC = pCTPwC
        self.edge_permutation = None

    def execute(self):
        self.current_solution = self.generate_solution()
        # r = 3
        for _ in range(self.nIter):
        # k = 1
        # while r > k:
            neighbor_permutation = self.two_opt()
            neighbor_solution = self.calc_fitness(neighbor_permutation)
            # k = 1 if neighbor_solution.fitness > self.best.fitness else k + 1
            self.update_best(neighbor_solution, neighbor_permutation)
            print(self.current_solution.fitness)
        return self.current_solution

    def calc_fitness(self, permutation):
        return GA(populatio_size=20, population=None, generations=100, mutation_rate=0.2, crossing_rate=0.4,
                  permutation=permutation, pCTPwC=self.pCTPwC).execute()

    def generate_solution(self):
        permutation = [edge for edge in self.pCTPwC.f.keys()]
        self.edge_permutation = permutation
        return self.calc_fitness(permutation)

    def update_best(self, other, other_permutation):
        if self.current_solution.fitness > other.fitness:
            self.current_solution = copy.deepcopy(other)
            self.edge_permutation = copy.deepcopy(other_permutation)

    def generate_population_ga(self, edge_permutation, size_population):
        # # para fazer um novo individuo: vai copiando ate um random > 0.9
        # # para a metade começa no inicio
        # # para a outra metade começa do fim
        # pop = []
        # for _ in range(size_population):
        #     a = randint(1,len(edge_permutation))
        #     b = randint(1,len(edge_permutation))
        #     if a > b:
        #         a,b = b,a
        #     chromosomes = edge_permutation[:a:] + edge_permutation[a:b+1:][::-1] + edge_permutation[b+1::]
        #     pop.append(individual(self.pCTPwC.m, chromosomes))
        # return pop
        return

    def two_opt(self):
        a = randint(1, len(self.edge_permutation))
        b = randint(1, len(self.edge_permutation))
        if a > b:
            a, b = b, a
        chromosomes = self.edge_permutation[:a:] + self.edge_permutation[a:b + 1:][::-1] + self.edge_permutation[b + 1::]
        assert(len(chromosomes) == len(self.edge_permutation))
        return chromosomes

    def generate_permutation_edges(self):
        edges = [i for i in self.pCTPwC.f.keys()]
        shuffle(edges)
        return edges
