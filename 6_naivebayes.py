from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
import seaborn as sns

df=sns.load_dataset('titanic')

df['age']=df['age'].fillna(df['age'].mean())

x=df[['age']]
y=df['survived']

x_train,x_test, y_train,y_test=train_test_split(x,y)
model=GaussianNB()
model.fit(x_train,y_train)
print("accuracy is :", model.score(x_test, y_test))
