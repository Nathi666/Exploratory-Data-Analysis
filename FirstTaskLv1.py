import os
import pandas as pd
import matplotlib.pyplot as plt

print(os.getcwd())
os.chdir(r"C:\Users\user\Desktop\EDA")
print(os.getcwd())
data = pd.read_csv("1) iris.csv")
print(data.head())
print(data.info())
print(data.describe())

plt.scatter(data['sepal_length'],data['sepal_width'], marker='x')
plt.title(" Scatter Plot showing the relationship between Sepal_Length and  sepal_width")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("sepal Width (cm)")
plt.grid(True)
plt.show()
plt.savefig("Sepal_Relationship.png")


