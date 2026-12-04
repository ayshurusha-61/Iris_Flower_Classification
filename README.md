Iris Flower Classification Using Machine Learning

About the Project

This project focuses on classifying Iris flowers into three species: Setosa, Versicolor, and Virginica using Machine Learning.

I used Python and the Random Forest algorithm to train a model that predicts the flower species based on sepal and petal measurements.

The project uses the Iris dataset from Scikit-learn. It also includes data exploration, visualizations, model training, and performance evaluation.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

Project Structure

Iris_Flower_Classification/
│
├── iris_flower_classification.py
├── Iris Flower Distribution.jpeg
├── Flower Species.jpeg
├── Confusion Matrix.jpeg
└── README.md

Project Workflow

1. Load the Iris dataset.
2. Explore the dataset and check for missing values.
3. Visualize the distribution of flower species.
4. Separate input features and target values.
5. Split the dataset into training and testing data.
6. Train the Random Forest model.
7. Predict flower species.
8. Evaluate the model using accuracy, classification report, and confusion matrix.

Results and Visualizations

1. Iris Flower Distribution

This graph shows the distribution of the three flower types using numerical labels. Each species contains 50 samples.

"Iris Flower Distribution" (Iris%20Flower%20Distribution.jpeg)

2. Flower Species Distribution

This graph displays the number of flowers belonging to each species: Setosa, Versicolor, and Virginica.

"Flower Species" (Flower%20Species.jpeg)

3. Confusion Matrix

The confusion matrix compares actual flower species with predicted species. It shows that most flowers were classified correctly.

"Confusion Matrix" (Confusion%20Matrix.jpeg)

Model Performance

- Algorithm: Random Forest Classifier
- Training Data: 80%
- Testing Data: 20%
- Model Accuracy: 90%

The model correctly classified 27 out of 30 test samples.

Sample Prediction

The model was tested with the following flower measurements:

[5.1, 3.5, 1.4, 0.2]

Predicted Flower: Setosa

How to Run the Project

1. Install the required libraries:

pip install pandas numpy matplotlib seaborn scikit-learn

2. Run the Python file:

python iris_flower_classification.py

The program displays dataset information, graphs, model accuracy, the classification report, confusion matrix, and sample prediction.

Conclusion

Through this project, I learned how to explore and visualize a dataset, train a Machine Learning model, and evaluate its performance using Python. The Random Forest algorithm achieved 90% accuracy on the test data and successfully predicted the species of a new Iris flower.
