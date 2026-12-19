# ~ from SA import *
from file_ import *
# ~ from SA import *
from SA_mane import *
# ~ from setCoverProblem import *
# ~ import sys

def get_some(g):
	v = []
	for i in range(1,len(g)):
		if g[i] != -1:
			v.append(i)
	return -1 if len(v) == 0 else v[randint(0,len(v)-1)]

# ~ param = sys.argv[1:]
# ~ archive = param[0]
# ~ r = int(param[1])
# ~ p = int(param[2])
r = 6
p = 5
pCTPwC = read_file_edges("pmed1", r, p)

primarios = [21,11,22,25,2]
is_server = [0 for i in range(pCTPwC.n)]
for i in range(1,pCTPwC.n):
	if i in primarios:
		is_server[i] = 1


# set_cover_problem
g = [0 for i in range(pCTPwC.n)]

if True:
	for i in range(1,pCTPwC.n):
		if is_server[i] == 1:
			g[i] = -1
			for j in range(1,pCTPwC.n):
				if pCTPwC.z[(i,j)] == 1:
					g[j] = -1

	while True:
		a = get_some(g)
		if a == -1:
			break
			
		for i in range(1,pCTPwC.n):
			if pCTPwC.z[(a,i)] == 1:	
				g[i] = -1			
		g[a] = -1
		
		is_server[a] = 2

	print(is_server)

	for i in range(1,pCTPwC.n):
		if is_server[i] == 0:
			flag = False
			for j in range(1,pCTPwC.n):
				if is_server[j] >= 1 and pCTPwC.z[(j,i)] == 1:
					flag = True
					break
			assert(flag == True)
		


server_S = [2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 58, 59, 61, 62, 63, 64, 65, 66, 67, 68, 69, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]



for i in range(1,pCTPwC.n):
	if (i in server_S) and is_server[i] == 0:
		is_server[i] = 2


SA = SimulatedAnnealing(100,1,0.99,100,pCTPwC,is_server)
SA.execute()
print(SA.melhor_fitness)





