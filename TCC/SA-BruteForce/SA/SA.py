from math import exp
from random import uniform, random, randrange, shuffle, randint
from copy import deepcopy


is_server = []
not_server = []
N = None
pCTPwC = None

pai = []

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


def make_tree(graph):
	tree = [-1 for i in range(N)]
	queue = [0]
	tree[0] = 0
	while queue:
		u = queue.pop(0)	
		for v in graph[u]:
			if tree[v] == -1:
				tree[v] = u
				queue.append(v)
	for i in range(N):
		assert(tree[i] != -1)
	return tree	

def tree_init2():
	union_find_init()
	graph = [[] for i in range(N)]
	
	for i in range(1,N):
		if is_server[i] == 1:
			joinSets(0,i)
			graph[0].append(i)
	v = []
	for a,b in pCTPwC.f:
		if a != 0 and b != 0:
			v.append((pCTPwC.f[(a,b)],a,b))

	v.sort(key=lambda tup : tup[0])
	
	print(v)
	
	for c,a,b in v:
		if findSet(a) != findSet(b):
			joinSets(a,b)
			graph[b].append(a)
			graph[a].append(b)
	return make_tree(graph)
			
def make_graph(tree):
	graph = [[] for i in range(N)]
	for i in range(N):
		if tree[i] >= 0:
			graph[tree[i]].append(i)
			# ~ graph[i].append(tree[i])
	return graph

def nodes_in_subtree(x,tree):
	graph = make_graph(tree)
	vis = [False for i in range(N)]
	queue = [x]
	r = []
	while queue:
		u = queue.pop(0)
		for v in range(1,N):
			if vis[v] == False:
				vis[v] = True
				r.append(v)
				queue.append(v)	
	return r
	

def tree_init(): # fazer uma arvore geradora minima here!
	tree = [-2 for i in range(N)]
	tree[0] = -1
	
	vis = [False for i in range(N)]
	queue = []
	for i in range(1,N):
		if is_server[i] == 1:
			queue.append(i)
			vis[i] = True
			tree[i] = 0
			
	while len(queue) > 0:
		shuffle(queue)
		u = queue.pop(0)
		cnt = 0
		for v in range(1,N):
			if vis[v] == False and (u,v) in pCTPwC.f and is_server[v] != 1:
				vis[v] = True
				tree[v] = u
				cnt += 1
				queue.append(v)
				if cnt == 3:
					break
	for i in range(1,N):
		assert(vis[i] == True)
	# assert que todos nos foram visitados
	return tree
	

def calc_cost(tree):
	# ~ print(tree)
	tot_cost = 0
	for i in range(1,N):
		if tree[i] > 0:
			# ~ print("batata   ",tree[i],i,(tree[i],i) in pCTPwC.f)
			tot_cost += pCTPwC.f[(tree[i],i)]
		if is_server[i] == 2:
			u = i
			while tree[u] > 0:
				# ~ print(u)
				tot_cost += pCTPwC.c[(u,tree[u],1)]
				u = tree[u]
	# ~ print(tot_cost)
	return tot_cost
	
def not_in_tree(tree):
	v = []
	for i in range(1,N):
		if tree[i] == -2:
			v.append(i)
	return v

def in_tree(tree):
	v = []
	for i in range(1,N):
		if tree[i] != -2 and is_server[i] == 0:
			v.append(i)
	return v
	
def in_tree_not_primary(tree):
	v = []
	for i in range(1,N):
		if tree[i] > 0:
			v.append(i)
	return -1 if len(v) == 0 else v[randint(0,len(v)-1)]


def in_tree_all(tree):
	v = []
	for i in range(1,N):
		if tree[i] != -2:
			v.append(i)
	return v
	


def remove_node(tree1):
	tree = deepcopy(tree1)
	# remove um no da tree que n eh um servidor, a->b->c .: excluir b => a-->c	
	v = in_tree(tree)
	
	me,tree_me = 10000000000,tree1
	for a in v:
		b = tree[a]
		c = tree[b]
		if a > 0 and (a,c) in pCTPwC.f:
			flag = True
			tree = deepcopy(tree1)
			for i in range(N):
				if tree[i] == b:
					if (i,c) in pCTPwC.f:
						tree[i] = c
					else:
						flag = False
						break
			if flag:
				cost = calc_cost(tree)
				if me > cost or random() > 0.5:
					return tree ################
					me = cost
					tree_me = tree
	return tree_me
	
def add_node(tree1): 
	# adciona um no entre 2 nos, a->c .: adcionar b => a->b->c
	C = in_tree_all(tree1)
	B = not_in_tree(tree1) 
	shuffle(C)
	shuffle(B)
	me,tree_me = 1000000000000000,tree1
	for c in C:
		for b in B:
			flag = True
			tree = deepcopy(tree1)
			a = tree[c]
			if (a,b) in pCTPwC.f and (b,c) in pCTPwC.f:
				for i in range(N):
					if tree[i] == a:
						if (i,b) in pCTPwC.f:
							tree[i] = b
						else:
							flag = False
							break
				if flag:
					cost = calc_cost(tree)
					if me > cost or radom() > 0.5:
						return tree ################
						me = cost
						tree_me = tree
	return tree_me
	

def replace_edge_in_same_subtree(tree1):
	x = in_tree_not_primary(tree1)
	
	if x < 0:
		return tree1
		
	r = x
	ascendentes = nodes_in_subtree(x,tree1)
	tree_me,me = tree1,1000000000
	for y in ascendentes:
		if (x,y) in pCTPwC.f:
			tree = deepcopy(tree1)
			tree[x] = y
			cost = calc_cost(tree)		
			if me > cost or radom() > 0.5:
				return tree ################
				me, tree_me = cost, tree
		return tree_me

def replace_edge(tree1):
	x = in_tree_not_primary(tree1)
	shuffle(x)
	tree_me,me = tree1,1000000000
	
	for y in range(1,N):
		if y == x:
			continue
		if x > 0 and y > 0 and (tree1[y],x) in pCTPwC.f and (tree1[x],y) in pCTPwC.f and tree1[x] != tree1[y] and tree1[x] != y and tree1[y] != x:
			flag = True
			u = y
			while tree1[u] > 0:
				# ~ print(1)
				if u == x:
					flag = False
					break
				u = tree1[u]
			if not flag or u == x:
				break
			
			u = x
			while tree1[u] > 0:
				# ~ print(2)
				if u == y:
					flag = False
					break
				u = tree1[u]
			
			if not flag or u == y:
				break
			
			tree = deepcopy(tree1)
			
			px = tree[x]
			py = tree[y]
			tree[x] = py
			tree[y] = px
			
			cost = calc_cost(tree)
			
			if me > cost or radom() > 0.5:
				return tree ################
				me = cost
				tree_me = tree
	return tree_me
	
	
def search_random(tree):
	if random() >= 0.7:
		return remove_node(tree)
	return add_node(tree)

def neighbor_search(tree):
	return replace_edge_in_same_subtree(tree)
	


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

		self.tree_atual = tree_init2()

		self.melhor_tree = self.tree_atual
		self.fitness_atual = calc_cost(self.tree_atual)
		self.melhor_fitness = self.fitness_atual

		print("arvore inicial: ",self.melhor_tree)
		print("custo: ", self.melhor_fitness)


    def local_search(self,tree):
		return search_random(tree)
        
        
    def neighbor(self,tree):
        return replace_edge_in_same_subtree(tree)


    def execute(self):
        while self.initialTemperature > self.finalTemperature:
            for i in range(self.nIter):
                tree_vizinha = self.neighbor(self.tree_atual)
                tree_vizinha = self.local_search(tree_vizinha)
                fitness_vizinha = calc_cost(tree_vizinha)
                
                # ~ print(fitness_vizinha)

                if self.fitness_atual > fitness_vizinha or exp(-(fitness_vizinha - self.fitness_atual)/self.currentTemperature) > uniform(0, 1):
                    self.tree_atual, self.fitness_atual = tree_vizinha, fitness_vizinha
                    if self.melhor_fitness > self.fitness_atual:
                        self.melhor_fitness,self.melhor_tree = self.fitness_atual,self.tree_atual
            self.initialTemperature *= self.alfa


