# Student Performance Prediction System

This project was completed as part of an AI Internship.  
The goal of this project is to predict a student's exam performance (PASS/FAIL) based on their study hours, attendance, and previous scores using a machine learning model.

## Project Overview
- The system uses **Python** and **scikit-learn** library for building a **Logistic Regression** model.
- The dataset `student_data.csv` contains student details such as hours studied, attendance percentage, previous scores, and result.
- The model is trained to predict whether a student will PASS or FAIL in their exams.
- Users can enter new data (study hours, attendance, previous score) to get a prediction.

## How it Works
1. Load the dataset.
2. Select features (`hours_studied`, `attendance`, `previous_score`) and target (`result`).
3. Split data into training and testing sets.
4. Train a **Logistic Regression** model.
5. Test the model and calculate **accuracy**.
6. Accept user input to predict future student performance.

## Author
Sarthak Kaduskar
