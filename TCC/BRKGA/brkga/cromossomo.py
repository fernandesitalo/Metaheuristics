from random import random

from brkga.decodificador import decodifica


class cromossomo(object):
    ch_aresta = None
    ch_vertice = None
    fitness = None

    def __init__(self, pCTPwC, dna_aresta=None, dna_vertice=None):
        if dna_aresta is None:
            self.ch_aresta = [random() for _ in range(pCTPwC.m)]
        else:
            self.ch_aresta = dna_aresta

        if dna_vertice is None:
            self.ch_vertice = [random() for _ in range(pCTPwC.n - 1)]
        else:
            self.ch_vertice = dna_vertice

    def get_fitness(self):
        return self.fitness

    def calc(self, pCTPwC):
        if self.fitness is None:
            self.fitness = decodifica( self.ch_vertice, self.ch_aresta, pCTPwC)
