House Price Prediction App

An end-to-end machine learning project that predicts house prices based on property characteristics such as size, location, type, condition, and sale date. The project includes data preprocessing, feature engineering, model training, and deployment via an interactive **Streamlit** web application.

---

## Project Overview

This project demonstrates a complete machine learning workflow:

* Data loading and preprocessing
* Feature engineering (categorical encoding, date features)
* Model training and persistence
* Interactive web-based deployment using Streamlit

Users can input property details through a web interface and instantly receive an estimated house price.

---

## Features

* Predict house prices using a trained ML pipeline
* Handles categorical variables (Location, Property Type, Condition)
* Extracts temporal features from sale date (year & month)
* User-friendly Streamlit interface
* Cached model and data loading for better performance

---

## Tech Stack

* **Python**
* **Pandas** – data manipulation
* **Scikit-learn** – machine learning pipeline
* **Streamlit** – web application
* **Joblib** – model serialization
* **Excel** – dataset format

---

## Project Structure

```
├── app.py                         # Streamlit application
├── House_price_prediction.ipynb      # Jupyter notebook (EDA & model training)
├── best_model_pipeline.pkl        # Trained ML pipeline
├── Case Study 1 Data.xlsx          # Dataset
├── README.md                       # Project documentation
```

---

## How It Works

1. The trained machine learning pipeline is loaded from a `.pkl` file.
2. User inputs property details through the Streamlit UI.
3. Inputs are transformed to match the model’s expected feature set.
4. The model predicts the estimated house price.
5. The result is displayed instantly in the app.

---

## Running the App Locally

### Clone the repository

```bash
git clone https://github.com/your-username/house-price-prediction-app.git
cd house-price-prediction-app
```

### Install dependencies

```bash
pip install -r requirements.txt
```

*(If you don’t have a requirements file yet, I can generate one for you.)*

### Run the Streamlit app

```bash
streamlit run app3.py
```

---

## Input Parameters

* **Location**
* **Property Type**
* **Condition** (Poor, Fair, Good, New)
* **Size (Sq Ft)**
* **Number of Bedrooms**
* **Sale Date**

---

## Output

* **Estimated House Price** displayed in real time

