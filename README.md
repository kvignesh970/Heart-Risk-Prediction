# Heart-Risk-Prediction
An intelligent heart attack risk prediction system using machine learning.

# ❤️ Heart Risk Prediction System

### An Intelligent System for Predicting Heart Attack Risk Using Machine Learning

## 📌 Project Overview

Heart Risk Prediction is a machine learning-based web application designed to predict the possibility of heart attack risk based on patient health parameters.

The system uses machine learning algorithms to analyze medical attributes and generate predictions through a user-friendly web interface.

The main objective is to assist in early risk assessment and encourage users to take preventive healthcare measures.

## 🎯 Objectives

- Predict potential heart attack risk using machine learning.
- Analyze patient health parameters.
- Provide an easy-to-use web interface.
- Support early risk awareness.
- Display prediction results to users.

## 🚀 Features

- User-friendly web interface.
- Patient health information input.
- Machine learning-based risk prediction.
- Multiple model and ensemble approaches.
- Prediction results visualization.
- Patient data management.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Backend | Django |
| Database | SQLite |
| Machine Learning | Scikit-learn, CatBoost |
| Data Processing | Pandas, NumPy |
| Model Storage | Pickle |
| Development Tools | VS Code, Jupyter Notebook |

## 🤖 Machine Learning Algorithms

The project uses the following machine learning approaches:

1. **CatBoost Classifier** – A gradient boosting algorithm that handles structured datasets effectively.
2. **Extra Trees Classifier** – An ensemble learning algorithm that combines multiple randomized decision trees.
3. **Voting Classifier** – An ensemble technique that combines predictions from multiple machine learning models.

The project also uses feature scaling and data preprocessing to prepare patient information for prediction.

## 📊 Input Parameters

The system considers health-related parameters such as:

- Age
- Gender
- Blood Pressure
- Cholesterol
- Blood Sugar
- Maximum Heart Rate
- ST Depression (Oldpeak)

## 📂 Project Structure

```text
Heart-Risk-Prediction/
│
├── Heart/
├── predictor/
├── static/
├── catboost_info/
│
├── manage.py
├── model.ipynb
├── data.csv
├── encoded_data.csv
│
├── catboost_model.pkl
├── voting_model.pkl
├── stacking_clf.pkl
├── scaler.pkl
│
├── README.md
└── requirements.txt
```

*Note: Adjust the structure to match the final files in your repository. Do not upload temporary training files or sensitive patient information.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Heart-Risk-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Heart-Risk-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Django Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

```text
http://127.0.0.1:8000/
```

## 🔬 Working Process

1. User enters the required health parameters.
2. The application collects the input data.
3. Data preprocessing and feature scaling are performed.
4. The trained machine learning model processes the input.
5. The system generates a heart risk prediction.
6. The prediction result is displayed on the web interface.

## 🔮 Future Enhancements

- Improve prediction accuracy with advanced machine learning techniques.
- Integrate explainable AI techniques such as SHAP and LIME.
- Develop a mobile-friendly application.
- Add downloadable prediction reports.
- Improve data visualization and patient history management.

## ⚠️ Disclaimer

This project is developed for educational and research purposes only. Its predictions are not a substitute for professional medical diagnosis or treatment.

## 👨‍💻 Author

**K. Vignesh**

B.Tech – Computer Science and Engineering (AI & ML)

Interested in Python Development, Full Stack Development, Artificial Intelligence and Machine Learning.

---

⭐ If you find this project interesting, consider giving this repository a star!

**Thank you for visiting my project!** ❤️
