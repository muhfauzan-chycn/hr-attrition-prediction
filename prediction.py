import pandas as pd
import joblib

# Load model
model = joblib.load("model/model_attrition.pkl")

# Data contoh karyawan
employee_data = {
    'Age': 35,
    'BusinessTravel': 1,
    'DailyRate': 800,
    'Department': 2,
    'DistanceFromHome': 5,
    'Education': 3,
    'EducationField': 1,
    'EnvironmentSatisfaction': 3,
    'Gender': 1,
    'HourlyRate': 60,
    'JobInvolvement': 3,
    'JobLevel': 2,
    'JobRole': 4,
    'JobSatisfaction': 3,
    'MaritalStatus': 1,
    'MonthlyIncome': 4000,
    'MonthlyRate': 15000,
    'NumCompaniesWorked': 2,
    'OverTime': 0,
    'PercentSalaryHike': 12,
    'PerformanceRating': 3,
    'RelationshipSatisfaction': 3,
    'StockOptionLevel': 1,
    'TotalWorkingYears': 10,
    'TrainingTimesLastYear': 3,
    'WorkLifeBalance': 3,
    'YearsAtCompany': 5,
    'YearsInCurrentRole': 3,
    'YearsSinceLastPromotion': 1,
    'YearsWithCurrManager': 3,
    'WorkLifeBalance_Label': 2,
    'JobSatisfaction_Label': 2
}

# Ubah ke DataFrame
df = pd.DataFrame([employee_data])

# Prediksi
prediction = model.predict(df)

# Interpretasi hasil
if prediction[0] == 1:
    print("Prediction Result: Employee likely to LEAVE the company.")
else:
    print("Prediction Result: Employee likely to STAY in the company.")