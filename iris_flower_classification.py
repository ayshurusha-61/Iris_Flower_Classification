import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

iris = load_iris()

df = pd.DataFrame(
iris.data,
columns=iris.feature_names
)

df['species'] = iris.target

print(df.head())

print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nDataset Description:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

df['species'].value_counts().plot(kind='bar')

plt.title("Iris Flower Distribution")
plt.xlabel("Flower Type")
plt.ylabel("Count")

plt.show()

df['species_name'] = df['species'].map({
0: 'Setosa',
1: 'Versicolor',
2: 'Virginica'
})

df['species_name'].value_counts().plot(kind='bar')

plt.title("Iris Flower Distribution")
plt.xlabel("Flower Species")
plt.ylabel("Number of Flowers")
plt.show()

X = df.drop(['species', 'species_name'], axis=1)

y = df['species']

print(X.head())
print(y.head())

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
X, y,
test_size=0.2,
random_state=42,
stratify=y
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

print("Model trained successfully!")

y_pred = model.predict(X_test)

print("Predicted flower types:")
print(y_pred)

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy * 100, "%")

from sklearn.metrics import classification_report

print(classification_report(
y_test,
y_pred,
target_names=iris.target_names
))

from sklearn.metrics import confusion_matrix
import seaborn as sns

cm = confusion_matrix(y_test, y_pred)

sns.heatmap(cm, annot=True, fmt='d',
xticklabels=iris.target_names,
yticklabels=iris.target_names)

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

new_flower = pd.DataFrame(
[[5.1, 3.5, 1.4, 0.2]],
columns=iris.feature_names
)

prediction = model.predict(new_flower)

print("Predicted Flower:",
iris.target_names[prediction[0]])