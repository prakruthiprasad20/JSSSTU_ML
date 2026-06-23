from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

iris=load_iris()
x=iris.data

model=KMeans(n_clusters=3)
clusters=model.fit_predict(x)
print(clusters)
plt.scatter(x[:,0], x[:,1], c=clusters)
plt.show()