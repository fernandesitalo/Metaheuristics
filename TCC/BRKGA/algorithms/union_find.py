class union_find(object):
    def __init__(self, n):
        self.n = n
        self.pai = [i for i in range(self.n)]

    def findSet(self, i):
        if self.pai[i] == i:
            return i
        self.pai[i] = self.findSet(self.pai[i])
        return self.pai[i]

    def isSameSet(self, i, j):
        return self.findSet(i) == self.findSet(j)

    def joinSets(self, i, j):
        self.pai[self.findSet(i)] = self.pai[self.findSet(j)]