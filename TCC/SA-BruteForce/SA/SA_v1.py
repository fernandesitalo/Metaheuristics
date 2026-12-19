from math import exp
from random import uniform, random, randrange, shuffle, randint
from copy import deepcopy

# arvore que vou chutar uma resposta!!!!!!!

# sei os vertices primarios 
# sei os verties secundarios

# preciso construir a arvore de forma minima.

# is_server, vetor que marca se o vertice i eh servidor.
# se is_server eh true, n podemos retirar esse vertice da solucao.


is_server = []
not_server = []
N = None
pCTPwC = None

def make_graph(tree):
	graph = [[] for i in range(N)]
	for i in range(N):
		if tree[i] >= 0:
			graph[tree[i]].append(i)
			# ~ graph[i].append(tree[i])
	return graph
	
	

def bfs_color(graph, color, init, c):
	# color vai ser meu visitados
	queue = []
	queue.append(init)
	while queue:
		u = queue.pop(0)	
		color[u] = c
		for v in graph[u]:
			if color[v] == 0:
				color[v] = c
				queue.append(v)

def tree_init():
	tree = [-2 for i in range(N)]
	tree[0] = 0
	
	vis = [False for i in range(N)]
	queue = []
	for i in range(1,N):
		if is_server[i] == 1:
			queue.append(i)
			vis[i] = True
			tree[i] = 0

	while len(queue) > 0:
		# ~ shuffle(queue)
		u = queue.pop(0)
		for v in range(1,N):
			if vis[v] == False and (u,v) in pCTPwC.f:
				vis[v] = True
				tree[v] = u
				queue.append(v)
		
	for i in range(1,N):
		assert(vis[i] == True)
	# assert que todos nos foram visitados
	return tree
	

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


def calc(tree):
	# ~ passa pelo vetor, controi um grafo mesmo. faz um bfs a partir do no zero. e para cada no secundario soma o custo do cabo.
	# ~ para cada aresta soma o custo da trincheira
	# build the graph
	graph = make_graph(tree)
	return bfs_cost(make_graph(tree))

def not_in_tree(tree):
	v = []
	for i in range(1,N):
		if tree[i] == -2:
			v.append(i)
			
	return -1 if len(v) == 0 else v[randint(0,len(v)-1)]

def in_tree(tree):
	v = []
	for i in range(1,N):
		if tree[i] != -2 and is_server[i] == 0:
			v.append(i)
			
	return -1 if len(v) == 0 else v[randint(0,len(v)-1)]

def in_tree_all(tree):
	v = []
	for i in range(1,N):
		if tree[i] != -2:
			v.append(i)
	return -1 if len(v) == 0 else v[randint(0,len(v)-1)]
	

def remove_node(tree1):
	tree = deepcopy(tree1)
	# remove um no da tree que n eh um servidor, a->b->c .: excluir b => a-->c	
	a = in_tree(tree)
	b = tree[a]
	c = tree[b]
	if a > 0 and (a,c) in pCTPwC.f:
		# ~ assert((a,b) in pCTPwC.f)
		# ~ assert((c,b) in pCTPwC.f)
		for i in range(N):
			if tree[i] == b:
				if (i,c) in pCTPwC.f:
					tree[i] = c
				else:
					return tree1
		return tree
	return tree1
	
def add_node(tree1): 
	tree = deepcopy(tree1)
	# adciona um no entre 2 nos, a->c .: adcionar b => a->b->c

	c = in_tree_all(tree)
	b = not_in_tree(tree) 
	a = tree[c]
	if a > 0 and b > 0 and (a,b) in pCTPwC.f and (b,c) in pCTPwC.f:
		for i in range(N):
			if tree[i] == a:
				if (i,b) in pCTPwC.f:
					tree[i] = b
				else:
					return tree1 
		tree[b] = a
		return tree
	return tree1
	
def replace_edge(tree1):
	tree = deepcopy(tree1)
	x = in_tree(tree)
	if x > 0:
		tree[x] = -2
		color = [0 for i in range(N)]
		bfs_color(make_graph(tree),color,x,1)
		#x eh de cor 1
		v = []
		for i in range(1,N):
			if color[i] == 0:
				v.append(i)
		
		if len(v) == 0:
			return tree1
			
		y = v[randint(0, len(v)-1)]
		
		if (x,y) in pCTPwC.f:
			tree[x] = y
			return tree
	return tree1

def search_random(tree):
	if random() >= 0.5:
		return remove_node(tree)
	return add_node(tree)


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

		# gera uma tree inicial qualquer
		self.tree_atual = tree_init()

		self.melhor_tree = self.tree_atual
		self.fitness_atual = bfs_cost(make_graph(self.tree_atual))
		self.melhor_fitness = self.fitness_atual

		print("arvore inicial: ",self.melhor_tree)
		print("custo: ", self.melhor_fitness)


    def local_search(self,tree):
		return search_random(tree)
        
        
    def neighbor(self,tree):
        return replace_edge(tree)


    def execute(self):
        while self.initialTemperature > self.finalTemperature:
            for i in range(self.nIter):
                tree_vizinha = self.neighbor(self.tree_atual)
                tree_vizinha = self.local_search(tree_vizinha)
                fitness_vizinha = bfs_cost(make_graph(tree_vizinha))
                # ~ print(fitness_vizinha)

                if self.fitness_atual > fitness_vizinha or exp(-(fitness_vizinha - self.fitness_atual)/self.currentTemperature) > uniform(0, 1):
                    self.tree_atual, self.fitness_atual = tree_vizinha, fitness_vizinha
                    if self.melhor_fitness > self.fitness_atual:
                        self.melhor_fitness,self.melhor_tree = self.fitness_atual,self.tree_atual
            self.initialTemperature *= self.alfa


