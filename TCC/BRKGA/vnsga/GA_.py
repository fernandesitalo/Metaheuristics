import copy
from random import randint


class GA(object):

    def __init__(self, populatio_size, population, generations, mutation_rate, crossing_rate, permutation, pCTPwC):
        self.population_size = populatio_size
        self.pCTPwC = pCTPwC
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossing_rate = crossing_rate
        self.permutation = permutation
        self.population = self.create_population()

    def execute(self):
        pop = list(self.population)

        MUTATION_SIZE = int(self.mutation_rate * self.population_size)  # mutation
        CROSSING_SIZE = int(self.crossing_rate * self.population_size)  # crossing

        for _ in range(self.generations):
            pop_mutation = [self.mutation() for i in range(MUTATION_SIZE)]
            pop_crossing = [self.crossing(pop) for _ in range(CROSSING_SIZE)]
            pop = self.elitism(self.classification(pop_mutation + pop_crossing + pop))
        return pop[0]

    def classification(self, pop):
        for i in range(len(pop)):
            pop[i].calc_fitness(self.permutation, self.pCTPwC)
        return sorted(pop, key=individual.get_fitness, reverse=False)

    def mutation(self):
        return individual(self.pCTPwC.n - 1, None)

    def crossing(self, pop):

        assert (len(pop) == self.population_size)

        pai1 = pop[randint(0, self.population_size - 1)].vertex_permutation
        pai2 = pop[randint(0, self.population_size - 1)].vertex_permutation

        pos = randint(0, self.pCTPwC.p)

        filho = pai1[:pos:]

        ok = [ False for _ in range(self.pCTPwC.n)]
        for i in filho:
            ok[i] = True

        for i in pai2:
            if not ok[i]:
                filho.append(i)
                ok[i] = True

        assert (len(filho) == self.pCTPwC.n - 1)

        return individual(self.pCTPwC.n - 1, filho)

    def elitism(self, pop):
        return pop[:self.population_size:]

    def create_population(self):
        return self.classification([individual(self.pCTPwC.n - 1, None) for _ in range(self.population_size)])
