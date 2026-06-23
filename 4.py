from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

iris=load_iris()

df=pd.DataFrame(iris.data)
sns.heatmap(df.corr(), annot=True)
plt.show()

def minmax(d, n, maxPlayer, vals):
    if d==3:
        return vals[n]
    if maxPlayer:
        return max(minmax(d+1, 2*n, False, vals), minmax(d+1, 2*n+1, False, vals))
    else:
        return min(minmax(d+1, 2*n, True, vals), minmax(d+1, 2*n+1, True, vals))
    
vals=[3,5,6,9,1,2,0,-1]
print("optimal val is :", minmax(0,0,True,vals))