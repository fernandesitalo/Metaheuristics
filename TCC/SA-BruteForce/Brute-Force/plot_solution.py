import matplotlib.pyplot as plt

filename = "plot_graphic"
with open(filename) as file:
	n = int(file.readline())
	r = float(file.readline())
	x = [0 for i in range(n)]
	y = [0 for i in range(n)]
	t = [0 for i in range(n)]
	for i in range(n):
		x[i],y[i],t[i] = map(int,file.readline().split())
		
	m = int(file.readline())
	u = [ 0 for i in range(m)]
	v = [ 0 for i in range(m)]
	for i in range(m):
		u[i],v[i] = map(int,file.readline().split())
	
	


	fig, ax = plt.subplots()
	
	
	
	plt.scatter(x, y)
	
	# ~ plt.style.use()
	# ~ plt.plot(x, y)
	# ~ plt.title('SEU TÍTULO LINDO')
	
	L = []
	for i in range(n):
		if t[i] != 0:
			if t[i] == 2:
				circle = plt.Circle((x[i], y[i]), r , color='r', alpha=0.1)
			elif t[i] == 1:
				circle = plt.Circle((x[i], y[i]), r , color='b', alpha=0.1)
			L.append(circle)
	
	
	for i in range(m):
		xx = [x[u[i]], x[v[i]]]
		yy = [y[u[i]], y[v[i]]]
		plt.plot(xx,yy)
	
	
	
	for circle in L:
		ax.add_artist(circle)
	plt.axis([-2, 30, -2, 30])
	# ~ plt.ylim(-5, 5)
	# ~ plt.xlim(15,15)
	plt.show()



