# import copy
#
# from brkga.cromossomo import cromossomo
#
#
# class VNS2(object):
#     def __init__(self, nIter, pCTPwC):
#         self.nIter = nIter
#         self.best = None
#         self.pCTPwC = pCTPwC
#
#     def execute(self):
#         self.best = self.generate_solution()
#         r = 10
#         for _ in range(self.nIter):
#             k = 1
#             while r > k:
#                 current_solution = self.generate_solution()
#                 neighbor_solution = self.local_search(current_solution, self.P)
#
#                 k = 1 if neighbor_solution.fitness > current_solution.fitness else k + 1
#
#                 self.update_best(current_solution)
#                 self.update_best(neighbor_solution)
#
#         return self.best
#
#     def local_search(self, chromosome, P):
#         return two_opt(chromosome, P)
#
#     def generate_solution(self):
#         ret = cromossomo(self.P)
#         ret.calc(self.P)
#         return ret
#
#     def update_best(self, other):
#         if self.best.fitness > other.fitness:
#             self.best = copy.deepcopy(other)
