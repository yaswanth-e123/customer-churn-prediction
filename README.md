Customer Churn Prediction API

Project Overview

This project builds a machine learning model to predict customer churn based on order behavior, delivery time, shipping cost, and payment patterns.

The trained model is deployed as a REST API using FastAPI, allowing real-time churn predictions.

The system processes input features, applies feature engineering, scales the data, and returns:

churn probability

churn prediction (0 = not churn, 1 = churn)


Problem Statement

Customer churn is a major challenge for e-commerce companies. Identifying customers likely to churn allows businesses to:

take proactive retention actions

offer discounts or incentives

improve customer satisfaction

This project predicts churn based on customer order behavior.


Dataset Features

The model uses the following features:

Feature	Description
payment_installments----Number of payment installments
price-------Product price
freight_value-------Shipping cost
delivery_days-------Days taken for delivery
approval_time_hours-------Order approval time
order_month-------Month of purchase
order_dayofweek--------Day of week of purchase
order_total_cost-----------Total order cost (price + freight)
high_shipping---------High shipping cost indicator
shipping_ratio----------Shipping cost ratio
shipping_expensive--------Expensive shipping flag
many_installments---------High installment count
is_weekend-----Weekend order indicator

Target variable:

churn = 1 if review_score <= 2
churn = 0 otherwise


MACHINE LEARNING PIPELINE

Raw Data Loading
→ Data Understanding
→ Primary Key / Foreign Key Validation
→ Data Cleaning
→ Aggregate tables where needed
→ Merge datasets
→ Post-merge validation
→ Feature Engineering
→ Train/Test Split
→ Scaling
→ SMOTE (training data only)
→ Model Training
→ Hyperparameter Tuning
→ Threshold Optimization
→ Model Saving (pickle)
→ FastAPI Deployment
→ API Deployment

MODELS TESTED

The following models were evaluated:
Logistic Regression

Decision Tree

Random Forest

Gradient Boosting

XGBoost

LightGBM

The LightGBM model performed best and was selected for deployment.




API Implementation

The model is served using FastAPI.

Endpoint
POST /predict
Example Request
{
  "payment_installments": 2,
  "price": 120,
  "freight_value": 20,
  "delivery_days": 10,
  "approval_time_hours": 5,
  "order_month": 6,
  "order_dayofweek": 2
}
Example Response
{
  "churn_probability": 0.10,
  "prediction": 0
}



Installation:

- Clone the repository:

- git clone <repo-url>
-cd cutomer_churn

Install dependencies:
- pip install -r requirements.txt

Run the API:
- uvicorn app:app --reload

Open Swagger UI:
- http://127.0.0.1:8000/docs


Docker Deployment:

Build Docker image:
- docker build -t churn-api .

Run container:
- docker run -p 8000:8000 churn-api


Future Improvements:

- Possible improvements for this project:
 - Add customer lifetime value features
- Use time-based churn definition
- Add monitoring and logging
- Deploy on cloud platforms (AWS / GCP / Azure)
- Implement CI/CD pipeline

Technologies Used:

- Python
- Pandas
- Scikit-learn
- LightGBM
- FastAPI
- Docker



Author

Yaswanth

Machine Learning / AI Developer