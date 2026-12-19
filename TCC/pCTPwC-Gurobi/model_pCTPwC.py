import gurobipy as gp
from gurobipy import GRB
from collections import namedtuple
from interface_pCTPwC import *

'''
	controi o modelo matematico exposto na formulacao do trabalho
'''
def build_and_run_model_gurobi(I):
	# Create a new model
	m = gp.Model()
	m.setParam('TimeLimit', 60*60*5)
	
	_x = m.addVars(I.f.keys(), obj = I.f , vtype=GRB.BINARY, name='_x')
	_g = m.addVars(I.c.keys(), obj = I.c , vtype=GRB.BINARY, name='_g')
	_y = m.addVars(I.y.keys(), vtype=GRB.BINARY, name='_y') # custo dos SERVIDORES ?

	# Objetivo automaticamente setado implicitamente com base nas variaveis de decisao passadas e seus respectivos coeficientes
	
	# Create Constraints
	for i in range(1,I.n):
		for v in range(I.n):
			m.addConstr(_g.sum(v,'*',i) - _g.sum('*',v,i) ==  (-_y[i] if(v == i) else (_y[i] if(v == 0) else 0)) ,"(2)")
			
	for i in range(1,I.n):
		for u in range(I.n):
			for v in range(I.n):
				if u != v and (u,v) in I.f:
					m.addConstr(_g[u,v,i] <= _x[u,v] , "(3)")
					
	for v in range(1,I.n):
		m.addConstr(_x.sum('*',v) <= 1, "(4)")
		
	m.addConstr(_x.sum(0,'*') == I.p, "(5)")

	for j in range(1,I.n):
		m.addConstr(gp.quicksum( I.z[i, j] * _y[i] for i in range(1,I.n) ) >= 1 , "(6)")
	
	
	m.optimize()
	
	print_solution(m,_x,_g,_y,I.r,I.p)
