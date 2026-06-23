import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

df = sns.load_dataset('titanic')

df['age'] = df['age'].fillna(df['age'].mean())

X = df[['age']]
y = df['survived']

X_train, X_test, y_train, y_test = train_test_split(X, y)

model = GaussianNB()

model.fit(X_train, y_train)

print(model.score(X_test, y_test))