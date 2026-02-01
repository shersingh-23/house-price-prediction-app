import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

st.set_page_config(
    page_title="House Price Prediction",
    layout="centered"
)

st.title("House Price Prediction App")


@st.cache_resource
def load_model():
    return joblib.load("best_model_pipeline.pkl")

model = load_model()


@st.cache_data
def load_data():
    return pd.read_excel("Case Study 1 Data.xlsx")

df = load_data()


condition_order = {
    "Poor": 1,
    "Fair": 2,
    "Good": 3,
    "New": 4
}

locations = sorted(df["Location"].dropna().unique())
types = sorted(df["Type"].dropna().unique())
conditions = list(condition_order.keys())


st.header("Enter Property Details")

location = st.selectbox(
    "Location",
    locations,
    key="location"
)

property_type = st.selectbox(
    "Property Type",
    types,
    key="type"
)

condition = st.selectbox(
    "Condition",
    conditions,
    key="condition"
)

size = st.number_input(
    "Size (Sq Ft)",
    min_value=200,
    max_value=10000,
    value=1500,
    key="size"
)

bedrooms = st.number_input(
    "Bedrooms",
    min_value=1,
    max_value=10,
    value=3,
    key="bedrooms"
)



sale_date = st.date_input(
    "Sale Date",
    value=datetime.today(),
    min_value=datetime(1900, 1, 1),
    max_value=datetime.today(),
    key="sale_date"
)


sale_year = sale_date.year
sale_month = sale_date.month

condition_encoded = condition_order[condition]


input_dict = {
    "Size": size,
    "Bedrooms": bedrooms,
    "Sale_Year": sale_year,
    "Sale_Month": sale_month,
    "Condition_Encoded": condition_encoded
}

input_df = pd.DataFrame([input_dict])


for loc in locations:
    input_df[f"Location_{loc}"] = 1 if loc == location else 0

for t in types:
    input_df[f"Type_{t}"] = 1 if t == property_type else 0


model_features = model.feature_names_in_
input_df = input_df.reindex(columns=model_features, fill_value=0)


if st.button("Predict Price", key="predict"):
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated House Price: **{prediction:,.2f}**")


