import joblib
import pandas as pd
from pathlib import Path

MODEL_PATH = Path("data/models/best_model.pkl")

model = joblib.load(MODEL_PATH)

sample_event = pd.DataFrame(
    [
        {
            "category_name": "Technical",
            "day_of_week": "Monday",
            "weather_condition": "Light Rain",
            "venue_capacity": 250,
            "is_weekend": 0,
            "is_holiday": 0,
            "month": 8,
            "day": 18,
            "start_hour": 10,
        }
    ]
)

prediction = model.predict(sample_event)

print(f"Predicted Attendance: {round(prediction[0])}")