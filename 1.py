from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

iris=load_iris()

x=iris.data[:,0]
y=iris.data[:,1]

plt.scatter(x,y);
plt.xlabel("len")
plt.ylabel("width")
plt.show()

def obj(x):
    -x**2+5

def hill(start,step):
    curr=start

    while True:
        left=curr-step
        ryt=curr+step

        if obj(left)>obj(curr):
            curr=left
        elif obj(ryt)>obj(curr):
            curr=ryt
        else:
            break
    return curr
solu=hill(-2,0.1)
print("solu is:", solu)
print("max value is :", obj(solu))
        