from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
import matplotlib.pyplot as plt

iris=load_iris()

x=iris.data
y=iris.target

model=PCA(n_components=2)
data=model.fit_transform(x)
plt.scatter(data[:,0], data[:,1], c=y)
plt.title("pca")
plt.show()

model=LinearDiscriminantAnalysis(n_components=2)
data=model.fit_transform(x,y)
plt.scatter(data[:,0], data[:,1], c=y)
plt.title("lda")
plt.show()