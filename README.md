# Construction Material & Cost Estimator

This project builds a machine learning-powered Streamlit application that estimates construction materials and total project cost from basic house design inputs.

## Features

- Data preprocessing and feature engineering
- Exploratory data analysis (EDA)
- Regression-based material prediction
- Model evaluation using MAE, MSE, RMSE, and R²
- Model persistence with joblib
- Interactive Streamlit web app
- Visual outputs for analysis and portfolio use

## Input Features

- House area (sqft)
- Number of floors
- Number of bedrooms
- Number of bathrooms
- Wall type (brick or concrete)
- Roof type (concrete or tiles)

## Predicted Outputs

- Cement bags
- Bricks or stones units
- Steel bars (kg)
- Sand (m³)
- Gravel (m³)
- Estimated total cost (LKR)

## Project Structure

- data/construction_materials.csv: sample training data
- src/data_loader.py: loads the dataset
- src/preprocess.py: prepares features and target values
- src/train.py: trains and saves the regression model
- src/predict.py: predicts materials for new inputs
- src/evaluate.py: creates visualizations
- app.py: Streamlit web application

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Train the model:
   ```bash
   python -m src.train
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Example

The app will allow users to enter basic house details and instantly receive estimated material quantities and a total construction cost.
