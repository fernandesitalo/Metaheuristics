arq = open("in_out")
r = int(arq.readline())
p = int(arq.readline())
valas = int(arq.readline())
for i in range(valas):
	a,b = map(int,arq.readline().split())
cables = int(arq.readline())

s = {}
for i in range(cables):
	a,b,c = map(int,arq.readline().split())
	s[(a,b)] = 1

v = []
for a,b in s.keys():
	v.append((a,b))
	
for a,b in v:
	if s[(a,b)] == 1:
		print("* {} --> {}".format(a,b))
		s[(a,b)] = 2
		for c,d in v:
			if s[(c,d)] == 1 and b == c:
				print("** {} --> {}".format(c,d))
				s[(c,d)] = 2
