# 🎓 AI-Based Student Performance Prediction System

An intelligent student academic performance prediction system built using Python, Machine Learning and Streamlit.
## 🌐 Live Demo

**Live Application:** https://ai-based-student-performance-prediction-8hxnkjnpthslc4uwgjjy2a.streamlit.app/

**GitHub Repository:** https://github.com/ravipatirajesh93-rgb/AI-Based-Student-Performance-Prediction
## 📌 Project Overview

The AI-Based Student Performance Prediction System predicts whether a student is likely to Pass or Fail based on academic and lifestyle information.

The system uses a custom K-Nearest Neighbors (KNN) classification algorithm and provides an interactive dashboard for student performance analysis.

## ✨ Features

- Student Pass/Fail prediction
- Prediction confidence percentage
- Student information dashboard
- Personalized student recommendations
- Dataset analytics and summary metrics
- Marks distribution visualization
- Pass vs Fail distribution chart
- Study Hours vs Final Marks visualization
- Download student dataset as CSV
- Professional black-themed dashboard

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Custom K-Nearest Neighbors (KNN)

## 📂 Project Structure

```text
Student_Performance_Prediction/
│
├── app.py
├── ml_model.py
├── train_model.py
├── generate_dataset.py
├── students.csv
├── student_model.pkl
├── requirements.txt
└── README.md
```

## 📊 Dataset Details

The project uses 500 synthetically generated student records.

Input features:

- Study Hours
- Attendance
- Previous Marks
- Assignments Completed
- Sleep Hours

Output:

- Pass
- Fail

**Note:** The dataset is synthetic and intended for educational demonstration. Model performance on this dataset does not represent validated real-world student prediction accuracy.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ravipatirajesh93-rgb/AI-Based-Student-Performance-Prediction.git
```

### 2. Open the project folder

```bash
cd AI-Based-Student-Performance-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Generate the dataset

```bash
python generate_dataset.py
```

### 7. Train the model

```bash
python train_model.py
```

### 8. Run the application

```bash
python -m streamlit run app.py
```

Open the application at:

```text
http://localhost:8501
```

## 🧠 Machine Learning Algorithm

This project implements a custom K-Nearest Neighbors (KNN) classifier.

The model:
1. Loads the generated student dataset.
2. Normalizes the input features.
3. Finds the nearest student records.
4. Predicts Pass or Fail based on the nearest neighbors.
5. Calculates prediction confidence from neighbor votes.

## 🎯 Project Objective

The main objective is to demonstrate how machine learning can be integrated into an interactive application to analyze student academic performance and provide educational recommendations.

## 👨‍💻 Author

Student Project – Open Innovation

## 📜 License

This project is intended for educational and academic purposes.