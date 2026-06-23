from sklearn.linear_model import Perceptron

x=[
    [0,0] , [0,1], [1,0], [1,1]
]

y=[0,0,0,1]
model=Perceptron()
model.fit(x,y)
for i in x:
    print(i, "->", model.predict([i])[0])

y=[0,1,1,1]
model=Perceptron()
model.fit(x,y)
for i in x:
    print(i, "->", model.predict([i])[0])
    
