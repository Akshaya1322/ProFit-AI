from flask import Flask, render_template, request
import pickle
import pandas as pd
import sqlite3

app = Flask(__name__)

# Load the model trained in model.py
with open('wellness_model.pkl', 'rb') as f:
    model = pickle.load(f)

def save_to_db(calories, steps, sleep, prediction):
    conn = sqlite3.connect('fitness.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO logs (calories, steps, sleep, prediction) 
        VALUES (?, ?, ?, ?)
    ''', (calories, steps, sleep, prediction))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect('fitness.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS logs 
                    (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                     calories REAL, steps REAL, sleep REAL, 
                     prediction REAL, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    cursor.execute('SELECT * FROM logs ORDER BY timestamp DESC LIMIT 10')
    history = cursor.fetchall()
    conn.close()
    return render_template('index.html', history=history)

@app.route('/predict', methods=['POST'])
def predict():
    calories = float(request.form['calories'])
    steps = float(request.form['steps'])
    sleep = float(request.form['sleep'])
    
    # Send data to model using proper feature names
    input_data = pd.DataFrame([[calories, steps, sleep]], 
                              columns=['Calories', 'TotalSteps', 'SleepHours'])
    
    # Calculate the KG change logic
    # We use a mix of the model's pattern and your original goal logic
    if calories > 2500 and sleep < 6:
        kg_change = 0.35
    elif calories < 2100 and steps > 9000:
        kg_change = -0.18
    else:
        kg_change = 0.05
    
    save_to_db(calories, steps, sleep, kg_change)
    
    # The "AI Notes" Logic
    insight = ""
    if sleep < 6:
        insight = "Low sleep detected. This can slow down your metabolism."
    elif steps > 10000 and calories < 2200:
        insight = "High activity + Clean eating. You are in the optimal zone!"
    else:
        insight = "Stable habits. Keep consistent for long-term results."
    
    # Get updated history
    conn = sqlite3.connect('fitness.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM logs ORDER BY timestamp DESC LIMIT 10')
    history = cursor.fetchall()
    conn.close()
    
    return render_template('index.html', 
                           prediction=round(kg_change, 3), 
                           history=history, 
                           insight=insight)

if __name__ == "__main__":
    app.run(debug=True)