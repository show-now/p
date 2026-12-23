import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("laptop.csv")

X = df.drop(columns=['Laptop_ID', 'Price_INR'])
Y = df["Price_INR"]

X = pd.get_dummies(X, columns=["Brand", 'Processor'], drop_first=True)

model = LinearRegression()
model.fit(X, Y)

predicted_price = model.predict(X)

result = pd.DataFrame({
    "Actual_Price": Y.head(10),
    "Predicted_Price": predicted_price[:10].round(2)
})

print("First 10 Actual and Predicted Laptop Prices")
print(result)