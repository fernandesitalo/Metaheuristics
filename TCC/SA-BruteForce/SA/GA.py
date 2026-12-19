from random import random,choice, randint
from math import sin,pi

P = 5
R = 6
N = 10

primary_servers = []

class ga(object):
    populacao = []
    
    n_pop = 100
    geracoes = 20
    taxa_mutacao = 0.1
    taxa_cruzamento = 0.7

    def __init__(self):
        self.cria_populacao()

        for i in range(self.geracoes):
            for _ in range(int(self.populacao * self.taxa_mutacao)):
                self.mutacao()
            for _ in range(int(self.populacao * self.taxa_cruzamento)):
                self.cruzamento()
            self.classificacao()
            self.elitismo()

    def cria_populacao(self):
        for i in range(self.populacao):
            self.lista_cromossomos.append(Cromossomo(None))

    def mutacao(self):
        mutado = self.lista_cromossomos[randint(0,self.populacao)]
        pos = randint(0,19)
        mutado.bits[pos] = 1 if (mutado.bits[pos] == 0) else 0
        novo = Cromossomo(mutado.bits)
        self.lista_cromossomos.append(novo)

    def cruzamento(self):
        pai1 = self.lista_cromossomos[randint(0,self.populacao-1)]
        pai2 = self.lista_cromossomos[randint(0, self.populacao - 1)]
        pos = randint(0, 19)

        filho1 = []
        filho2 = []

        for i in range(20):
            if pos >= i:
                filho1.append(pai1.bits[i])
                filho2.append(pai2.bits[i])
            else:
                filho1.append(pai2.bits[i])
                filho2.append(pai1.bits[i])

        self.lista_cromossomos.append(Cromossomo(filho1))
        self.lista_cromossomos.append(Cromossomo(filho2))

    def classificacao(self):
        self.lista_cromossomos = sorted(self.lista_cromossomos,key = Cromossomo.get_fitness,reverse = False)

    def elitismo(self):
        for i in range(self.populacao,len(self.lista_cromossomos)):
            del self.lista_cromossomos[-1]
    
    def fix(self):
		# deixar a lista de servers de forma que n tenha servers repetidos.


class Cromossomo(object):
    servers_secondary = []
    fitness = None
    already_calculated = None
    
    def __init__(self, bits):
        if bits is None:
            self.bits = self.generate_sol()
        else:
            self.bits = bits
        self.valor_real = self.convercao_decimal(self.bits)
        self.valor_ajustado = self.valor_ajustado(self.valor_real)
        self.valor_objetivo = self.funcao(self.valor_ajustado)


    def generate_sol(self):
        aux = []
        for i in range(P):
			a = randint(1,N)
			while a in primary_servers:
				a = randint(1,N)
			aux.append(a)
        return aux
        
        
    def get_fitness(self):
		if self.already_calculated == False:
			secondary_servers = setCoverProblem(servers,pCTPwC)
			self.fitness = SA()
		return self.fitness
				
		

if __name__ == '__main__':
    a = ga()
