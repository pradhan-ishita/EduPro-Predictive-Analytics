# 🎓 EduPro Predictive Analytics

An end-to-end Machine Learning application that predicts the expected revenue of online courses using course, instructor, and enrollment data.

---

## 📌 Project Overview

EduPro Predictive Analytics helps educational platforms estimate the revenue of a course before launch. The application combines data preprocessing, feature engineering, machine learning, and interactive visualizations into a user-friendly Streamlit web application.

---

## 🚀 Features

- 📊 Interactive Analytics Dashboard
- 🔮 Revenue Prediction using Machine Learning
- 📈 Model Performance Analysis
- 📂 Dataset Explorer
- 📉 Interactive Charts
- 🏆 Automatic Best Model Selection
- 🎨 Modern Streamlit Interface

---

## 📂 Dataset

The project uses three datasets:

- 📚 Courses Dataset
- 👨‍🏫 Teachers Dataset
- 💰 Transactions Dataset

These datasets are merged and processed to build the final training dataset.

---

## 🤖 Machine Learning Pipeline

```text
Raw Data
     │
     ▼
Data Preprocessing
     │
     ▼
Feature Engineering
     │
     ▼
Train/Test Split
     │
     ▼
Model Training
     │
     ▼
Model Evaluation
     │
     ▼
Best Model Selection
     │
     ▼
Revenue Prediction
```

---

## 🏆 Models Evaluated

The following regression models were compared:

- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest Regressor
- Gradient Boosting Regressor ✅ (Best Model)

---

## 📊 Model Performance

| Metric | Value |
|---------|-------|
| Best Model | Gradient Boosting |
| R² Score | **0.9881** |
| MAE | Generated during training |
| RMSE | Generated during training |

---

## 📸 Application Pages

### 🏠 Home
Project overview and workflow.

### 📊 Dashboard
- KPI Cards
- Revenue by Subject
- Paid vs Free Courses
- Revenue Distribution
- Top Revenue Courses
- Dataset Preview

### 🔮 Prediction
Predict expected course revenue based on user inputs.

### 📈 Model Performance
- R² Score
- MAE
- RMSE
- Actual vs Predicted Plot
- Residual Plot
- Feature Importance

### ℹ️ About
Project description, objectives, technologies, and workflow.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Joblib

---

## 📁 Project Structure

```text
EduPro-Predictive-Analytics/
│
├── app/
│   ├── app.py
│   ├── app_utils.py
│   ├── assets/
│   │   └── style.css
│   └── pages/
│       ├── about.py
│       ├── dashboard.py
│       ├── model_performance.py
│       └── prediction.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── best_model.pkl
│
├── reports/
│
├── src/
│   ├── preprocessing.py
│   ├── feature_builder.py
│   └── train_model.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/EduPro-Predictive-Analytics.git
```

### Move into the project directory

```bash
cd EduPro-Predictive-Analytics
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app/app.py
```

---

## 🎯 Future Improvements

- Deep Learning Models
- Automated Hyperparameter Tuning
- Time-Series Revenue Forecasting
- User Authentication
- Cloud Deployment
- Export Predictions to PDF/Excel

---

## 👩‍💻 Author

**Ishita Pradhan**

Computer Science Engineering Student

KIIT University

---

## 📜 License

This project is developed for educational and portfolio purposes.