from sklearn.datasets import load_wine
import matplotlib.pyplot as plt
from queue import PriorityQueue

wine=load_wine()

plt.tricontourf(
    wine.data[:,0], wine.data[:,1], wine.data[:,2]
)
plt.colorbar()
plt.show()

g={
    'A':[('B',1), ('C', 3)],
     'B':[('G',2)],
    'C':[('G',1)],
    'G':[]
}

h = {
    'A':3,
    'B':2,
    'C':1,
    'G':0
}

q=PriorityQueue()
q.put((0, 'A'))

cost={'A':0}

while not q.empty():
    f, n=q.get()
    print(n)
    if n=="G":
        print("goal reached")
        break
    for nbr, w in g[n]:
        new_cost=cost[n]+w
        cost[nbr]=new_cost

        q.put((new_cost+h[nbr], nbr))