from random import randint, shuffle, random

from calculus.individual import individual


class GA(object):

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
            pop_crossing = [self.crossing2(pop) for _ in range(CROSSING_SIZE)]
            pop = self.elitism(self.classification(pop_mutation + pop_crossing + pop))
            print(pop[0].fitness)
        return pop[0]

    def classification(self, pop):
        for i in range(len(pop)):
            pop[i].calc_fitness(self.pCTPwC)
        return sorted(pop, key=individual.get_fitness, reverse=False)

    def mutation(self):
        return individual(self.pCTPwC)

    def crossing(self, pop):

        assert (len(pop) == self.population_size)

        pai1 = pop[randint(0, self.population_size - 1)]
        pai2 = pop[randint(0, self.population_size - 1)]

        # filho_vertex = []
        # ok = [False for _ in range(self.pCTPwC.n)]
        # vez = True
        # p1 = 0
        # p2 = 0
        # while len(filho_vertex) != self.pCTPwC.n-1:
        #     if vez:
        #         while self.pCTPwC.m > p1 and ok[pai1.vertex_permutation[p1]] is True:
        #             p1 += 1
        #         if self.pCTPwC.m > p1:
        #             filho_vertex.append(pai1.vertex_permutation[p1])
        #             ok[pai1.vertex_permutation[p1]] = True
        #     else:
        #         while self.pCTPwC.m > p2 and ok[pai2.vertex_permutation[p2]] is True:
        #             p2 += 1
        #         if self.pCTPwC.m > p2:
        #             filho_vertex.append(pai2.vertex_permutation[p2])
        #             ok[pai2.vertex_permutation[p2]] = True
        #     vez = not vez
        #############################
        pos_p = randint(1, self.pCTPwC.p)
        # pos_s = randint(self.pCTPwC.p + 1, self.pCTPwC.n - 1)

        filho_vertex = pai1.vertex_permutation[:pos_p:]

        ok = [False for _ in range(self.pCTPwC.n)]
        for i in filho_vertex:
            ok[i] = True

        for i in pai2.vertex_permutation:
            if not ok[i]:
                filho_vertex.append(i)
                ok[i] = True

        assert (len(filho_vertex) == self.pCTPwC.n - 1)

        #############################

        pos = randint(1, self.pCTPwC.m)

        ja_foi = {edge: False for edge in self.pCTPwC.f.keys()}
        # ja_foi = {}

        filho_edge = []

        vez = True
        p1 = 0
        p2 = 0
        while len(filho_edge) != self.pCTPwC.m:
            if vez:
                while self.pCTPwC.m > p1 and ja_foi[pai1.edge_permutation[p1]] is True:
                    p1 += 1
                if self.pCTPwC.m > p1:
                    filho_edge.append(pai1.edge_permutation[p1])
                    ja_foi[pai1.edge_permutation[p1]] = True
            else:
                while self.pCTPwC.m > p2 and ja_foi[pai2.edge_permutation[p2]] is True:
                    p2 += 1
                if self.pCTPwC.m > p2:
                    filho_edge.append(pai2.edge_permutation[p2])
                    ja_foi[pai2.edge_permutation[p2]] = True
            vez = not vez

        # for edge in filho_edge:
        #     ja_foi[edge] = True
        #
        # for edge in pai2.edge_permutation:
        #     if not ja_foi[edge]:
        #         ja_foi[edge] = True
        #         filho_edge.append(edge)

        assert (len(filho_edge) == self.pCTPwC.m)

        return individual(pCTPwC=self.pCTPwC, vertex_permutation=filho_vertex, edge_permutation=filho_edge)

    def crossing2(self, pop):

        assert (len(pop) == self.population_size)

        pai1 = pop[randint(0, self.population_size - 1)]
        pai2 = pop[randint(0, self.population_size - 1)]

        pos = 0

        if random() > 0.5:
            pos = randint(1, self.pCTPwC.n)
        else:
            pos = randint(1, self.pCTPwC.p)

        filho_vertex = pai1.vertex_permutation[:pos:]

        ok = [False for _ in range(self.pCTPwC.n)]
        for i in filho_vertex:
            ok[i] = True

        for i in pai2.vertex_permutation:
            if not ok[i]:
                filho_vertex.append(i)
                ok[i] = True

        assert (len(filho_vertex) == self.pCTPwC.n - 1)

        #############################
        pos = randint(1, self.pCTPwC.m)

        ja_foi = {edge: False for edge in self.pCTPwC.f.keys()}

        filho_edge = pai1.edge_permutation[:pos:]

        for edge in filho_edge:
            ja_foi[edge] = True

        for edge in pai2.edge_permutation:
            if not ja_foi[edge]:
                ja_foi[edge] = True
                filho_edge.append(edge)

        assert (len(filho_edge) == self.pCTPwC.m)
        return individual(pCTPwC=self.pCTPwC, vertex_permutation=filho_vertex, edge_permutation=filho_edge)


    def elitism(self, pop):
        return pop[:self.population_size:]

    def gen_sol_initial(self):
        edges = []
        for a, b in self.pCTPwC.f:  # valas
            edges.append((self.pCTPwC.f[(a, b)] + self.pCTPwC.c[(a, b)], (a, b)))
        permutation = [i + 1 for i in range(self.pCTPwC.n - 1)]
        shuffle(permutation)
        edges.sort(key=lambda tup: tup[0])

        edges_ok = [i for _, i in edges]

        return individual(pCTPwC=self.pCTPwC, vertex_permutation=permutation, edge_permutation=edges_ok)

    def create_population(self):
        return self.classification([self.gen_sol_initial() for _ in range(self.population_size)])
