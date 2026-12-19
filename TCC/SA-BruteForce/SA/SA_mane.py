from math import exp
from random import uniform, random, randrange, shuffle, randint
from copy import deepcopy


is_server = []
N = None
pCTPwC = None

pai = []

X = 3


def union_find_init():
	global pai
	pai = [i for i in range(N)]
	
def findSet(i):
	if pai[i] == i:
		return i
	pai[i] = findSet(pai[i])
	return pai[i]
	
def isSameSet(i,j):
	return findSet(i) == findSet(j)

def joinSets(i,j):
	pai[findSet(i)] = pai[findSet(j)]



def bfs_cost(graph):
	tot_cost = 0
	vis = [False for i in range(N)]
	queue = []
	for i in range(1,N):
		if is_server[i] == 1:
			queue.append((i,0))
			vis[i] = True
	while queue:
		u,cost = queue.pop(0)	
		if is_server[u] == 2:
			tot_cost += cost
		for v in graph[u]:
			if vis[v] == False:
				vis[v] = True
				tot_cost += pCTPwC.f[(u,v)]
				queue.append((v,cost + pCTPwC.c[(u,v,1)]))
	
	for i in range(1,N):
		if is_server == 2:
			assert(vis[i] == True)		
	return tot_cost	


def calc_cost(v):
	union_find_init()
	
	graph = [[] for i in range(N)]
	
	for i in range(1,N):
		if is_server[i] == 1:
			joinSets(0,i)
			graph[0].append(i)
		
	cnt = 0
	for a,b in v:
		if findSet(a) != findSet(b):
			if (is_server[a] == 0) + (is_server[a] == 0) + cnt <= X:
				joinSets(a,b)
				graph[b].append(a)
				graph[a].append(b)
				cnt += (is_server[a] == 0) + (is_server[a] == 0)
			
	return bfs_cost(graph)

def get_init_thing():
	thing = []
	for a,b in pCTPwC.f:
		u = min(a,b)
		v = max(a,b)
		if u != 0 and v != 0 and (u,v) not in thing:
			thing.append((pCTPwC.f[(u,v)],u,v))
	thing.sort(key = lambda tup : tup[0])
	thing1 = []
	for c,u,v in thing:
		thing1.append((u,v))
	return thing1

def pertuba(thing):
	a = randint(0,len(thing)/2)
	b = randint(0,len(thing)-1)
	l = min(a,b)
	r = max(a,b)
	while r > l:
		thing[r],thing[l] = thing[l],thing[r]
		r -= 1
		l += 1
	return thing
			
def vizinha(thing):
	for i in range(5):
		x = randint(0,len(thing)-2)
		thing[x],thing[x+1] = thing[x+1],thing[x]
	# ~ shuffle(thing)
	return thing

def search_random(t):
	return pertuba(t)
	
def neighbor_search(t):
	return vizinha(t)
	
# marcar aresta que faz ciclo e tentar jogar ela pra frente!
class SimulatedAnnealing(object):
    def __init__(self, initialTemperature, finalTemperature, alfa, nIter, pCTPwC_, is_server_):
		self.currentTemperature = initialTemperature
		self.initialTemperature = self.currentTemperature
		self.finalTemperature = finalTemperature
		self.alfa = alfa
		self.nIter = nIter
		global pCTPwC,N,is_server
		N = pCTPwC_.n
		pCTPwC = pCTPwC_
		is_server = is_server_

		self.tree_atual = get_init_thing()
		self.melhor_tree = self.tree_atual
		self.fitness_atual = calc_cost(self.tree_atual)
		self.melhor_fitness = self.fitness_atual

		print("arvore inicial: ",self.melhor_tree)
		print("custo: ", self.melhor_fitness)


    def local_search(self,t):
		return search_random(t)
        
        
    def neighbor(self,t):
        return neighbor_search(t)


    def execute(self):
        while self.initialTemperature > self.finalTemperature:
            for i in range(self.nIter):
                tree_vizinha = self.neighbor(self.tree_atual)
                # ~ tree_vizinha = self.local_search(tree_vizinha)
                fitness_vizinha = calc_cost(tree_vizinha)
                
                # ~ print(fitness_vizinha)

                if self.fitness_atual > fitness_vizinha or exp(-(fitness_vizinha - self.fitness_atual)/self.currentTemperature) > uniform(0, 1):
                    self.tree_atual, self.fitness_atual = tree_vizinha, fitness_vizinha
                    if self.melhor_fitness > self.fitness_atual:
                        self.melhor_fitness,self.melhor_tree = self.fitness_atual,self.tree_atual
            self.initialTemperature *= self.alfa
