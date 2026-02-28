import pandas as pd
from sklearn.linear_model import LinearRegression

# Agriculture dataset
data = {
    "rainfall":[100,200,150,300,250],
    "temperature":[25,30,28,35,32],
    "soil":[40,60,50,70,65],
    "yield":[20,35,30,50,45]
}

df = pd.DataFrame(data)

X = df[["rainfall","temperature","soil"]]
y = df["yield"]

model = LinearRegression()
model.fit(X,y)

def predict_yield(rainfall,temperature,soil):
    prediction=model.predict([[rainfall,temperature,soil]])
    return round(prediction[0],2)