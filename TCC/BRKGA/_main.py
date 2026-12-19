import sys
from collections import namedtuple
from time import time
from SA.SimulatedAnnealing import SimulatedAnnealing
from brkga.BRKGA import BRKGA
from ga.GA import GA
from ga_random_tree.GA_r import GA_r
from repository.file import read_file_edges

# batata = 'BRKGA'
from vns.VariableNeighbourhoodSearch import VariableNeighbourhoodSearch
from vnsga.VNS import VNS

# batata = 'other'
# batata = 'other'
# batata = 'GA'


if '__main__' == __name__:
    param = sys.argv[1:]
    archive = param[0]
    r = int(param[1])
    TL = int(param[2])
    # archive = 'pmed1'
    # r = 6
    # TL = 100
    pCTPwC = read_file_edges(archive, r)

    brkga = BRKGA(pop_size=70, pe=0.21, pm=0.16, pa=0.665, ger=0, time_limit=TL, pCTPwC=pCTPwC)
    I = brkga.execute()
    print(I.fitness)
    print(I.ch_aresta)
    print(I.ch_vertice)

    # param = sys.argv[1:]
    # archive = param[0]
    # r = int(param[1])

    # init = time()
    # pCTPwC = read_file_edges(archive, r)
    # B = VariableNeighbourhoodSearch(pCTPwC, 7 * 10 * pCTPwC.n)
    # sol = B.execute()
    # print(sol)
    # print(time() - init)
    # print(B.best.edge_permutation)
    # print(B.best.vertex_permutation)

    # A = SimulatedAnnealing(initialTemperature=1000,finalTemperature=10,alfa=0.99, nIter=100,pCTPC=pCTPwC)
    # A.execute()
    # print(A.melhor_fitness)

    # ga = GA_r(populatio_size=50, generations=100,
    #         mutation_rate=0.4, crossing_rate=0.4, pCTPwC=pCTPwC)
    # ans = ga.execute()
    # print(ans.fitness)

    # if batata == 'GA':
    # ga = GA(populatio_size=50, generations=1000,
    #         mutation_rate=0.3, crossing_rate=0.4, pCTPwC=pCTPwC).execute()
    # print(ga.fitness)

    # elif batata == 'BRKGA':
    #     TL = 60 * 5
    #     brkga = BRKGA(pop_size=120, pe=0.2, pm=0.18, pa=0.7, ger=0, time_limit=TL, pCTPwC=pCTPwC)
    #     I = brkga.execute()
    #     print(I.fitness)
    # else:
    #     vns = VNS(50, pCTPwC)
    #     I = vns.execute()
    #     print(I.fitness)
