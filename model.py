import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# --- 1. Load the Two Datasets ---
print("Loading Fitbit datasets...")
activity_df = pd.read_csv('dailyActivity_merged.csv')
sleep_df = pd.read_csv('minuteSleep_merged.csv')

# --- 2. Data Engineering: Merge & Aggregate ---
print("Merging minute-level sleep data into daily averages...")
sleep_df['date'] = pd.to_datetime(sleep_df['date'])
sleep_df['DateOnly'] = sleep_df['date'].dt.date

# Calculate total hours slept (where value=1 means asleep)
daily_sleep = sleep_df[sleep_df['value'] == 1].groupby(['Id', 'DateOnly']).size().reset_index(name='SleepMinutes')
daily_sleep['SleepHours'] = daily_sleep['SleepMinutes'] / 60

# Merge the two files on User ID and Date
activity_df['ActivityDate'] = pd.to_datetime(activity_df['ActivityDate']).dt.date
merged_df = pd.merge(activity_df, daily_sleep, left_on=['Id', 'ActivityDate'], right_on=['Id', 'DateOnly'])

# --- 3. Define Features and Target ---
X = merged_df[['Calories', 'TotalSteps', 'SleepHours']]
y = merged_df['Calories'] # Using calories as a proxy for metabolic activity

# --- 4. Train the Model ---
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# --- 5. Save the Model ---
with open('wellness_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print(f"Success! Model trained on {len(merged_df)} real-world merged records.")