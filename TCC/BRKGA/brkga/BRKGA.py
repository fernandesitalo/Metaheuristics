from time import time
from random import random, randint
from brkga.cromossomo import cromossomo


class BRKGA(object):

    def __init__(self, pop_size, pe, pm, pa, ger,time_limit, pCTPwC):
        self.pop_size = pop_size
        self.pe = pe
        self.pa = pa
        self.pm = pm
        self.ger = ger
        self.time_limit = time_limit
        self.pCTPwC = pCTPwC

    def execute(self):
        MUT = int(self.pop_size * self.pm)
        ELI = int(self.pe * self.pop_size)
        CRZ = int(self.pop_size - ELI - MUT)
        pop = self.cria_populacao()

        t_begin = time()
        while self.time_limit > int(time() - t_begin):
            # print("{}   {}".format(self.time_limit, int(time() - t_begin)))
            nova_pop_cpy = [pop[i] for i in range(ELI)]  # copia para proxima iteracao
            nova_pop_mut = [self.mutation() for _ in range(MUT)]  # etapa mutation
            nova_pop_crz = [self.crossing(pop) for _ in range(CRZ)]  # etapa crossing
            pop = nova_pop_cpy + nova_pop_mut + nova_pop_crz
            # assert (len(pop) == self.pop_size)
            pop = self.classification(pop)
        return pop[0]

    def calc_fitness_populacao(self, pop):
        for i in range(len(pop)):
            pop[i].calc(self.pCTPwC)

    def classification(self, pop):
        self.calc_fitness_populacao(pop)
        return sorted(pop, key=cromossomo.get_fitness, reverse=False)

    def mutation(self):
        return cromossomo(self.pCTPwC)

    def crossing(self, pop):
        ELI = int(self.pop_size * self.pe)  # tamanho da população de elitismo.
        a = pop[randint(0, ELI - 1)]
        b = pop[randint(ELI, self.pop_size - 1)]
        c_ch_aresta = [a.ch_aresta[i] if self.pa >= random() else b.ch_aresta[i] for i in range(self.pCTPwC.m)]
        c_ch_vertice = [a.ch_vertice[i] if self.pa >= random() else b.ch_vertice[i] for i in range(self.pCTPwC.n - 1)]
        return cromossomo(self.pCTPwC, c_ch_aresta, c_ch_vertice)

    def cria_populacao(self):
        return self.classification([cromossomo(self.pCTPwC) for i in range(self.pop_size)])