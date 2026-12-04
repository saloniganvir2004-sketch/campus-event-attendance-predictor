# Virtual Environment
.venv/

# Python
__pycache__/
*.py[cod]
*.pyo

# Jupyter
.ipynb_checkpoints/

# macOS
.DS_Store

# VS Code
.vscode/

# Logs
*.log

# SQLite
*.db
*.sqlite3

# Environment
.env

# Streamlit
.streamlit/secrets.toml

---

# Campus Event Attendance Predictor

An end-to-end machine learning and analytics project for analyzing historical campus events and predicting expected attendance. The project combines data collection, ETL processing, weather information, feature engineering, machine learning, automated pipeline execution, and an interactive Streamlit dashboard.

## Project Objectives

- Analyze historical campus event attendance.
- Study attendance patterns across event categories and weather conditions.
- Predict attendance for future events using machine learning.
- Automate data processing and model execution through a reusable pipeline.
- Provide an interactive dashboard for filtering, visualization, prediction, and data export.

## Key Features

- Event and weather data collection pipeline
- SQLite-based data storage
- Data preprocessing and feature engineering
- Multiple regression model comparison
- Automatic best-model selection
- Saved model persistence with Joblib
- Standalone attendance prediction script
- Automated ETL and ML pipeline runner
- Scheduled pipeline execution with logging
- Interactive Streamlit analytics dashboard
- Category, weather, date-range, and event-name filters
- Dynamic sidebar statistics and KPI cards
- Interactive Plotly visualizations
- Top-event analytics and attendance distribution
- CSV export of filtered event data
- ML-based attendance prediction interface
- Venue occupancy and predictive insights

## Technology Stack

| Area | Technologies |
| --- | --- |
| Programming | Python |
| Data Processing | Pandas |
| Machine Learning | Scikit-learn, Joblib |
| Database | SQLite |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Weather Data | Open-Meteo API |
| Automation | Python Schedule, Subprocess |
| Version Control | Git, GitHub |

## Project Workflow

```text
Event Data + Weather Data
          |
          v
     Data Collection
          |
          v
      SQLite Database
          |
          v
 Data Cleaning & Processing
          |
          v
   Feature Engineering
          |
          v
    Model Training
          |
          v
 Best Model Selection
          |
          v
   Saved ML Model
          |
          v
 Streamlit Dashboard
          |
          v
Attendance Prediction + Analytics
```

## Machine Learning Pipeline

The modeling pipeline prepares categorical and numerical event features, trains candidate regression models, evaluates their prediction error, selects the best-performing model, and saves the fitted pipeline for future inference.

Current model artifacts are stored under:

```text
data/models/
```

The saved best model is:

```text
data/models/best_model.pkl
```

## Dashboard Capabilities

The Streamlit dashboard provides:

- Historical event exploration
- Category and weather filtering
- Date-range filtering
- Event-name search
- Quick sidebar statistics
- Total, average, and maximum attendance KPIs
- Attendance by category visualization
- Attendance by weather visualization
- Attendance trend over time
- Attendance distribution analysis
- Top 5 events by attendance
- Filtered CSV download
- Future attendance prediction
- Venue occupancy estimation
- Capacity and turnout recommendations

## Dashboard Screenshots

### Dashboard Overview

![Campus Event Attendance Predictor dashboard overview](docs/screenshots/dashboard-overview.png)

### Attendance Analytics Summary

![Attendance analytics summary](docs/screenshots/dashboard-summary.png)

### Attendance Prediction

![Campus event attendance prediction interface](docs/screenshots/attendance-prediction.png)

## Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/saloniganvir2004-sketch/campus-event-attendance-predictor.git
cd campus-event-attendance-predictor
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the complete pipeline

```bash
python scripts/scheduler/run_pipeline.py
```

### 5. Run the dashboard

```bash
streamlit run dashboard/app.py
```

Then open the local Streamlit address displayed in the terminal.

## Automated Pipeline

The project includes a scheduler for automatic pipeline execution:

```bash
python scripts/scheduler/auto_scheduler.py
```

Pipeline execution history is written to:

```text
logs/pipeline.log
```

## Prediction Script

Attendance can also be predicted directly from the command line using:

```bash
python scripts/modeling/predict_attendance.py
```

## Project Structure

```text
campus-event-attendance-predictor/
├── dashboard/
│   └── app.py
├── data/
│   ├── models/
│   ├── processed/
│   └── staging/
├── database/
├── logs/
├── scripts/
│   ├── collectors/
│   ├── loaders/
│   ├── modeling/
│   ├── preprocessing/
│   └── scheduler/
├── README.md
└── requirements.txt
```

## Future Enhancements

- Expand the historical event dataset for stronger model evaluation.
- Add additional contextual features such as promotions, registrations, venue type, and academic calendar information.
- Compare additional regression and ensemble algorithms.
- Add model monitoring and prediction-history tracking.
- Deploy the Streamlit dashboard for public access.

## Author

**Saloni Ganvir**

MSc Artificial Intelligence & Data Analytics

---

> This project demonstrates an end-to-end applied machine learning workflow covering data engineering, predictive modeling, automation, analytics, and interactive application development.
