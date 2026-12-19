from copy import deepcopy
from math import exp
from random import uniform, random, shuffle

from SA.SimulatedAnnealing2 import SimulatedAnnealing2
from algorithms.union_find import union_find
from calculus.calculo import calculate_fitness
from calculus.individual import individual
from ga.GA import GA


class SimulatedAnnealing(object):
    def __init__(self, initialTemperature, finalTemperature, alfa, nIter, pCTPC, solucao_inicial=None):
        self.currentTemperature = initialTemperature
        self.initialTemperature = self.currentTemperature
        self.finalTemperature = finalTemperature
        self.alfa = alfa
        self.nIter = nIter
        self.pCTPC = pCTPC

        # gera uma solucao inicial qualquer
        if (solucao_inicial is None) or solucao_inicial == []:
            self.solucao_atual = self.gen_sol_initial()
        else:
            self.solucao_atual = solucao_inicial

        self.melhor_solucao = self.solucao_atual
        self.fitness_atual = calculate_fitness(self.pCTPC, self.melhor_solucao.vertex_permutation,
                                               self.melhor_solucao.edge_permutation)
        self.melhor_fitness = self.fitness_atual

    def execute(self):
        while self.initialTemperature > self.finalTemperature:
            print(self.melhor_fitness)
            for i in range(self.nIter):

                solucao_vizinha = self.solucao_atual.local_search3(self.pCTPC)

                fitness_vizinha = calculate_fitness(pCTPwC=self.pCTPC,
                                                    vertex_permutation=solucao_vizinha.vertex_permutation,
                                                    edge_permuration=solucao_vizinha.edge_permutation)

                solucao_vizinha.fitness = fitness_vizinha

                solucao_vizinha = self.melhoraSolucao(solucao_vizinha)

                # busca local da buca local

                if self.fitness_atual > fitness_vizinha or exp(
                        -(fitness_vizinha - self.fitness_atual) / self.currentTemperature) > uniform(0, 1):
                    self.solucao_atual, self.fitness_atual = solucao_vizinha, fitness_vizinha
                    if self.melhor_fitness > self.fitness_atual:
                        self.melhor_fitness, self.melhor_solucao = self.fitness_atual, self.solucao_atual
            self.initialTemperature *= self.alfa

    def melhoraSolucao(self, sol):
        # for _ in range(3):
        #     aux = sol.local_search3(self.pCTPC)
        #     aux.fitness = calculate_fitness(self.pCTPC, aux.vertex_permutation, aux.edge_permutation)
        #     if sol.fitness > aux.fitness:
        #         sol = deepcopy(aux)
        # return sol
        A = SimulatedAnnealing2(initialTemperature=20, finalTemperature=10, alfa=0.99, nIter=1, pCTPC=self.pCTPC,
                                solucao_inicial=sol)
        A.execute()
        return A.melhor_solucao

    def gen_sol_initial(self):
        edges = []
        for a, b in self.pCTPC.f:  # valas
            edges.append((self.pCTPC.f[(a, b)] + self.pCTPC.c[(a, b)], (a, b)))
        permutation = [i + 1 for i in range(self.pCTPC.n - 1)]
        shuffle(permutation)
        edges.sort(key=lambda tup: tup[0])

        edges_ok = [i for _, i in edges]

        return individual(pCTPwC=self.pCTPC, vertex_permutation=permutation, edge_permutation=edges_ok)
