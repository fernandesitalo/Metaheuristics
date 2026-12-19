from math import sqrt
from collections import namedtuple

instance = namedtuple("instance","r p n f c y z")
COST_SERVER = 0

'''
	retorna o numero tipo float lido.
'''
def read_float(arq):
	return float(arq.readline())
	
'''
	retorna uma namedTuple de acordo com a formulacao proposta.
'''
def read_file_edges(filename,r):
	arq = open(filename,"r")
		
	n = int(arq.readline()) + 1 # adicao do no artificial 0

	# distancias entre os vertices
	dist = {}
	for u in range(1,n):
		for v in range(1,n):
			dist_uv = read_float(arq)
			if dist_uv > 0:
				dist[(u,v)] = dist_uv
				
	# cost of trenchs
	# ~ f = { (u,v) : (read_float(arq) if(u and v) else 0)  for u in range(n) for v in range(n) }
	f = {}
	for u in range(n):
		for v in range(n):
			if u > 0  and v > 0:
				cost_trench = read_float(arq)
				if cost_trench > 0: # vala com custo negativo significa que ela n existe
					f[(u,v)] = cost_trench
			else:
				if v != 0: # somente aresta de ida (0) -> (v)
					f[(u,v)] = 0
			
	# cost of cables 		
	cable = {}
	for u in range(n):
		for v in range(n):
			if u > 0 and v > 0:
				cost_cable = read_float(arq)
				if cost_cable > 0: # cabo com custo negativo significa que ele n existe
					cable[(u,v)] = cost_cable
			else:
				if v != 0: # somente cabo de ida
					cable[(u,v)] = 0
				
	
	# cost of cables in variable in shape of gurobi accept
	c = {}
	for u in range(n):
		for v in range(n):
			for k in range(1,n):
				if u and v and k:
					if (u,v) in cable: # isto eh, so vou inserir a variavel cabo se for possivel, se existir uma vala!
						c[(u,v,k)] = cable[(u,v)]
				else:
					c[(u,v,k)] = 0
	
	# se o cliente i vai portar um servidor
	y = {(i) : COST_SERVER for i in range(1,n)}

	# por definicao o custo da vala e a distancia entre i e j
	is_covered = lambda i, j : 1 if( i == j or ( (i,j) in dist ) and dist[(i,j)] <= r) else 0 # na real n eh f, eh dist[i][j]
	
	# se o servidor em i alcanca o cliente j
	z = { (i,j) : is_covered(i,j) for i in range(1,n) for j in range(1,n)}	
	
	p = round(((n-1)*5)/100)
	
	return instance(n = n, r = r, p = p, f = f, c = c, z = z, y = y)
