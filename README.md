# Airbnb Rental Price Predictor

## Project Overview

The **Airbnb Rental Price Predictor** is a machine learning project designed to estimate the optimal nightly rental price for Airbnb listings based on key property attributes and location-related features. The goal of this project is to help hosts price their listings competitively and assist analysts in understanding the factors that influence short-term rental pricing.

This project follows a complete data science workflow, from data preprocessing and exploratory analysis to model training, evaluation, and prediction.

---

## Problem Statement

Airbnb hosts often struggle to determine the ideal price for their listings due to market fluctuations and multiple influencing factors such as location, property type, amenities, and availability.

This project aims to:
- Predict Airbnb rental prices accurately
- Identify the most influential features affecting pricing
- Provide a scalable and reusable pricing prediction pipeline

---

## Dataset

- **Source:** Airbnb Open Dataset (Kaggle)
- **Type:** Structured tabular data
- **Target Variable:** price
- **Key Features:**
  - Room type
  - Neighbourhood / location
  - Number of bedrooms and bathrooms
  - Minimum nights
  - Availability
  - Reviews and ratings

---

## Tools & Technologies

- **Programming Language:** Python
- **Libraries:**
  - Pandas, NumPy
  - Matplotlib, Seaborn
  - Scikit-learn
- **Environment:** Jupyter Notebook / Google Colab

---

## Project Workflow

### 1. Data Preprocessing
- Removed missing and inconsistent values
- Converted categorical variables using encoding techniques
- Handled outliers and skewed price distributions
- Scaled numerical features where required

### 2. Exploratory Data Analysis (EDA)
- Analyzed price distribution
- Studied correlations between features and price
- Visualized trends across room types and locations

### 3. Feature Engineering
- Selected relevant features based on correlation and importance
- Removed redundant and low-impact columns
- Created derived features where applicable

### 4. Model Building
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### 5. Model Evaluation
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

---

## Results

- Strong predictive performance on unseen data
- Location, room type, and availability identified as major price drivers
- Random Forest achieved the best overall performance

---

## How to Run the Project

1. Clone the repository
2. Install dependencies using requirements.txt
3. Open and run the notebook

---

## Future Improvements

- Deploy using Streamlit or Flask
- Add geospatial features
- Apply hyperparameter tuning
- Build a prediction API

---

## Author

**Syed Zorez**
Data Science & Machine Learning Enthusiast
