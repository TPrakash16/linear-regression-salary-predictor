import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error as mse , r2_score as rs

data = {"Ex":[1,2,3,4,5,6,7,8,9,10] , "Salary":[21500,28560,35000,39800,45600,49800,55000,60000,67000,70000]}
df = pd.DataFrame(data)

x = df[['Ex']]
y = df['Salary']

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(x_train,y_train)

y_pred = model.predict(x_test)

print("Slope(m):",model.coef_)
print("Intercept(c):",model.intercept_)
print("MSE:",mse(y_test,y_pred))
print("R2 Score:",rs(y_test,y_pred))

plt.scatter(x,y,color="blue")
plt.plot(x,model.predict(x),color="red")
plt.xlabel('Experience')
plt.ylabel('Salary')
plt.title('Linear Regression')
plt.grid(True,linestyle=":")
plt.show()


model.predict([[5]])