# Iris Flower Classification Using Machine Learning

A machine learning project that classifies Iris flowers into three species: **Setosa**, **Versicolor**, and **Virginica** using sepal and petal measurements.

The project uses Python and a **Random Forest Classifier** from Scikit-learn. It covers dataset exploration, visualization, model training, prediction, and performance evaluation.

## Overview

The model predicts the species of an Iris flower using four input features:

- Sepal length
- Sepal width
- Petal length
- Petal width

The project uses the built-in Iris dataset provided by Scikit-learn. It contains 150 samples, with 50 samples for each species.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Project Structure

    Iris_Flower_Classification/
    │
    ├── iris_flower_classification.py
    ├── Iris Flower Distribution.jpeg
    ├── Flower Species.jpeg
    ├── Confusion Matrix.jpeg
    └── README.md

## Project Workflow

1. Load the Iris dataset from Scikit-learn.
2. Explore the dataset and check for missing values.
3. Visualize the distribution of flower species.
4. Separate input features and target labels.
5. Split the dataset into training and testing sets.
6. Train a Random Forest Classifier.
7. Predict flower species.
8. Evaluate the model using accuracy, classification report, and confusion matrix.

## Visualizations

### 1. Iris Flower Distribution

Shows the distribution of the three flower species using numerical class labels. Each species contains 50 samples.

![Iris Flower Distribution](Iris%20Flower%20Distribution.jpeg)

### 2. Flower Species Distribution

Displays the number of samples belonging to Setosa, Versicolor, and Virginica.

![Flower Species Distribution](Flower%20Species.jpeg)

### 3. Confusion Matrix

Compares actual flower species with the species predicted by the model.

![Confusion Matrix](Confusion%20Matrix.jpeg)

## Model Performance

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Training Data | 80% |
| Testing Data | 20% |
| Test Samples | 30 |
| Accuracy | 90% |
| Correct Predictions | 27 out of 30 |

The model achieved **90% accuracy** on the test dataset.

## Sample Prediction

The model is tested with the following flower measurements:

    [5.1, 3.5, 1.4, 0.2]

**Predicted Species:** Setosa

## Getting Started

### Prerequisites

- Python
- pip package installer

### 1. Clone the Repository

    git clone <repository-url>
    cd Iris_Flower_Classification

### 2. Install Dependencies

    pip install pandas numpy matplotlib seaborn scikit-learn

### 3. Run the Project

    python iris_flower_classification.py

The program displays dataset information, visualizations, model accuracy, classification report, confusion matrix, and sample prediction.

## Conclusion

This project demonstrates a basic machine learning workflow using the Iris dataset. It covers data exploration, visualization, model training, prediction, and evaluation.

The Random Forest Classifier achieved **90% test accuracy**, correctly classifying 27 out of the 30 test samples.

## License

No license has been specified for this project.
