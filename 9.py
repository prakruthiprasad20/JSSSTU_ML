from sklearn.datasets import load_iris
from sklearn.cluster import AgglomerativeClustering
import matplotlib.pyplot as plt

iris=load_iris()
x=iris.data

model=AgglomerativeClustering(n_clusters=3, linkage='single')
clusters=model.fit_predict(x)
plt.scatter(x[:,0],x[:,1],c=clusters)
print(clusters)
plt.show()

model=AgglomerativeClustering(n_clusters=3, linkage='complete')
clusters=model.fit_predict(x)
plt.scatter(x[:,0], x[:,1] , c=clusters)
print(clusters)
plt.show()