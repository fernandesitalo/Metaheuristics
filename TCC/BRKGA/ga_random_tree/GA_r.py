from random import randint

from ga_random_tree.individual_r import individual_r


class GA_r(object):

    def __init__(self, populatio_size, generations, mutation_rate, crossing_rate, pCTPwC):
        self.population_size = populatio_size
        self.pCTPwC = pCTPwC
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossing_rate = crossing_rate
        self.population = self.create_population()

    def execute(self):
        pop = list(self.population)

        MUTATION_SIZE = int(self.mutation_rate * self.population_size)  # mutation
        CROSSING_SIZE = int(self.crossing_rate * self.population_size)  # crossing

        for _ in range(self.generations):
            pop_mutation = [self.mutation() for i in range(MUTATION_SIZE)]
            pop_crossing = [self.crossing(pop) for _ in range(CROSSING_SIZE)]
            pop = self.elitism(self.classification(pop_mutation + pop_crossing + pop))
            print(pop[0].fitness)
        return pop[0]

    def classification(self, pop):
        for i in range(len(pop)):
            pop[i].calc_fitness(self.pCTPwC)
        return sorted(pop, key=individual_r.get_fitness, reverse=False)

    def mutation(self):
        return individual_r(self.pCTPwC)

    def crossing(self, pop):

        assert (len(pop) == self.population_size)

        pai1 = pop[randint(0, self.population_size - 1)]
        pai2 = pop[randint(0, self.population_size - 1)]

        pos_p = randint(1, self.pCTPwC.p)

        filho_vertex = pai1.vertex_permutation[:pos_p:]

        ok = [False for _ in range(self.pCTPwC.n)]
        for i in filho_vertex:
            ok[i] = True

        for i in pai2.vertex_permutation:
            if not ok[i]:
                filho_vertex.append(i)
                ok[i] = True

        assert (len(filho_vertex) == self.pCTPwC.n - 1)

        a = randint(0,len(pai1.tree)-1)

        filho_tree = pai1.tree[:a:] + pai2.tree[a::]

        return individual_r(pCTPwC=self.pCTPwC, vertex_permutation=filho_vertex, tree = filho_tree)

    def elitism(self, pop):
        return pop[:self.population_size:]

    def create_population(self):
        return self.classification([individual_r(self.pCTPwC) for _ in range(self.population_size)])
