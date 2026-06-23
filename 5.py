from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

iris=load_iris()

plt.boxplot(iris.data)
plt.show()

def ab(d, n, maxp, v, a , b):
    if d==3:
        return v[n]
    if maxp:
        best=float('-inf')
        for i in range(2):
            best=max(best, ab(d+1, 2*n+i, False, v, a, b))
            a=max(a, best)
            if a>=b:
                break
        return best
    best=float('inf')
    for i in range(2):
        best=min(best, ab(d+1, 2*n+i, True, v,a,b))
        b=min(b, best)
        if a >=b:
            break

    return best
vals=[3,5,6,9,1,2,0,-1]
print("optimal value is :", ab(0,0,True, vals, float('-inf'), float('inf')))