import numpy as np
import numpy.linalg as la
import matplotlib.pyplot as plt
import random as rd
from itertools import combinations

#Begin by encoding the rule as a dictionary: the keys will be all triples with binary entries, and the value corresponding to each key will be that specified by the rule
eight = [(i,j,k) for i in range(2) for j in range(2) for k in range(2)]

def rev_binary_decomp(n):
    decomp = []
    while n>0:
        decomp.append(n%2)
        n = n//2
    return decomp
def rule(n): #0 <= n <256
    b = rev_binary_decomp(n) #Consider the binary decomposition of n
    while len(b)<8:
        b.append(0)
    return {k:v for k,v in zip(eight, b)}

def run_automaton(rul, time=64, n_cells=127):
    grid = np.zeros((time, n_cells), dtype=int)   #Start with a grid of time rows, n_cells columns, all zeros
    for j in range(n_cells): #Give random values to the first row
        grid[0][j] = rd.randint(0,1)
    for i in range(1, time): 
        for j in range(0,n_cells):
            grid[i][j] = rul[(grid[i-1][j-1], grid[i-1][j], grid[i-1][(j+1)%n_cells])]
    return grid
rule_number = 90 #If rule_number == 90 and the first row consists of a single black square, then we obtain the Sierpinski triangle
plt.imshow(run_automaton(rule(rule_number)), cmap="binary")
plt.title(f'Rule {rule_number}')
# plt.show()


def bipolar_rule(n):
    return {((-1)**i, (-1)**j, (-1)**k): (-1)**rule(n)[(i,j,k)] for (i,j,k) in rule(n)}


matX = np.array([[(-1)**i, (-1)**j, (-1)**k] for (i,j,k) in eight])
vecY_110 = np.array([v for v in bipolar_rule(110).values()])
vecW_110 = la.lstsq(matX,vecY_110)[0]
y_110 = matX @ vecW_110
print(vecW_110)
print(y_110)

vecY_126 = np.array([v for v in bipolar_rule(126).values()])
vecW_126 = la.lstsq(matX,vecY_126)[0]
y_126 = matX @ vecW_126
# print(y_126)
# print(vecW_126)


def phi(vector):
    indices = [c for k in range(len(vector)+1) for c in combinations(range(len(vector)), k)] #k must range over all of the possible lengths of subsets of range(len), including the empty set and the whole set
    return np.array([np.prod(vector[list(c)]) for c in indices])

matPhi = np.array([phi(x) for x in matX])
vecW2_110 = la.lstsq(matPhi, vecY_110)[0]
y2_110 = matPhi @ vecW2_110
print(vecW2_110)
print(y2_110)