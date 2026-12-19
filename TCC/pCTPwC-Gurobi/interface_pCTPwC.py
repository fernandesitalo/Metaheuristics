from gurobipy import GRB


'''
	imprime solucao encontrada pelo gurobi
'''

def print_solution(model,trench,cable,is_server,r,p):
	trench_ = model.getAttr("x",trench)
	cable_ = model.getAttr("x",cable)
	print("*_*_*_*_solution_*_*_*_*".format(model.objval))
	print(r)
	print(p)
	print(int(sum(trench_.values())))
	for u,v in trench_:
		if trench_[(u,v)] > 0:
			print('{} {}'.format(u,v))
	print(int(sum(cable_.values())))
	for u,v,i in cable_:
		if cable_[(u,v,i)] > 0:
			print('{} {} {}'.format(u,v,i))
	print(model.objval)

'''
https://www.gurobi.com/documentation/9.0/refman/solutionnumber.html#parameter:SolutionNumber
se n encontrou a otima, imprimir a melhor ate o momento (a ultima)
verificar o status da solucao, se otima...
'''
