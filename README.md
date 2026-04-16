# Pro-Fit AI: Predictive Health Analytics Engine

A Full-Stack Machine Learning application that forecasts physiological trends based on daily activity and granular sleep data.

## 🚀 Overview
Pro-Fit AI utilizes a **Random Forest Regressor** to analyze the relationship between caloric intake, physical movement, and sleep quality. Unlike traditional fitness trackers that only show historical data, this engine provides a **predictive forecast** for the user's next-day health metrics.

## 🛠️ Technical Stack
- **Backend:** Python (Flask)
- **Machine Learning:** Scikit-Learn (Random Forest Regression)
- **Data Engineering:** Pandas (ETL & Data Merging)
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Chart.js

## 📊 Key Features
- **Multi-Source Data Merging:** Engineered a pipeline to join disparate Fitbit datasets (Daily Activity + Minute-by-Minute Sleep logs).
- **Time-Series Visualization:** Real-time historical tracking using Chart.js to monitor predictive accuracy over time.
- **Automated Insights:** Logic-driven AI notes providing actionable feedback based on predicted patterns.

## 📈 Model Performance
The model was trained on the **Fitbit (Bellabeat) Consumer Habit Dataset**, processing 199+ merged records to identify non-linear correlations between sedentary behavior and active energy expenditure.
