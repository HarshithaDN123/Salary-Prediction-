import pandas as pd
from sklearn.linear_model import LinearRegression

data=pd.read_csv('predictor/Experience-Salary.csv')

x=data[['exp(in months)']]
y=data[['salary(in thousands)']]

model=LinearRegression()
model.fit(x,y)

def predict_salary(ex):
    return model.predict([[ex]])


print(predict_salary(120))
