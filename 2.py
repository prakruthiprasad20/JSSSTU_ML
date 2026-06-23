from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
from queue import  PriorityQueue

iris=load_iris()

ax=plt.axes(projection='3d')
ax.scatter(iris.data[:,0], iris.data[:,1], iris.data[:,2])
plt.show()

g={
    'A':['B', 'C'],
     'B':['D'],
    'C':['E'],
    'D':[],
    'E':['G'],
    'G':[]

}
h={
    'A':10,  'B':8,
    'C':6,
    'D':4,
    'E':2,
    'G':0
}

q=PriorityQueue()
q.put((h['A'], 'A'))

while not q.empty():
    _,n=q.get()
    print(n)
    if n=='G':
        print('\n goal reached')
        break
    for i in g[n]:
        q.put((h[i],i))
        

