# HawaHawa 🌬️ — Air Pollution Intelligence Dashboard

HawaHawa is an AI-powered air pollution intelligence platform built for Delhi, India. It combines real-time environmental data, machine learning prediction, and zone-level analysis to give citizens, researchers, and policymakers a clear picture of Delhi's air quality — and what can be done about it.

The name "HawaHawa" means "air" — a nod to the very thing we are trying to protect.

---

## Problem Statement

Delhi consistently ranks among the most polluted cities in the world. Air pollution in Delhi is not a single-source problem — it is a complex mix of vehicular emissions, industrial activity, seasonal stubble burning from neighbouring states like Punjab and Haryana, construction dust, and unfavourable geographical and weather conditions. Without a unified intelligence platform, it is difficult to understand which sources are dominant, which zones are most affected, and what interventions will have the most impact over the next 5 years.

HawaHawa solves this by bringing together data, ML prediction, and actionable recommendations in one dashboard.

---

## What HawaHawa Does

### Real-Time Pollution Monitoring
Displays the five key air quality indicators — AQI, PM2.5, PM10, NO2, and SO2 — with clear visual severity levels (Good, Moderate, Poor, Very Poor, Severe). Each metric is compared against WHO and CPCB safe limits so users immediately understand the risk.

### Historical Trend Analysis
Line and bar charts show how pollution levels have changed over time, allowing users to spot seasonal spikes (October–November stubble burning season), long-term trends, and the impact of any intervention measures.

### AI-Powered AQI Prediction
A Random Forest machine learning model trained on historical pollution data predicts AQI for the next 7 days. The model uses PM2.5, PM10, NO2, and SO2 as input features and learns the relationships between these pollutants to forecast future air quality levels. This helps citizens plan outdoor activities and gives authorities advance warning of dangerous air quality episodes.

### Pollution Source Classification
Using a rule-based classifier built on pollutant ratios, HawaHawa identifies the dominant pollution source in real time:
- High NO₂ + PM2.5 → Vehicular emissions
- High SO₂ + PM10 → Industrial activity
- High PM2.5 with low SO₂ (seasonal) → Stubble burning from Punjab/Haryana
- Low across all pollutants → Green zone

This feature directly addresses the question: "Today, what is making Delhi's air so bad?"

### Delhi Zone Analysis
Delhi is not uniformly polluted. HawaHawa breaks the city into distinct zones — industrial areas like Okhla, high-traffic zones like Anand Vihar, residential areas like Rohini, and green zones like Lodhi Garden — and shows the average AQI and pollution profile for each. This helps target interventions precisely rather than applying blanket city-wide policies.

### Greenery Impact Recommendations
One of the most unique features of HawaHawa is its greenery recommendation engine. Based on the AQI level of a zone, it calculates how many trees per square kilometre need to be planted over the next 5 years to achieve a meaningful reduction in pollution levels. This turns the dashboard from a monitoring tool into an action planning tool.

---

## Machine Learning Details

The prediction model is a **Random Forest Regressor** trained on historical air quality data containing daily readings of PM2.5, PM10, NO2, SO2, and AQI across different Delhi zones and seasons. The model:

- Is trained on 80% of the dataset and tested on the remaining 20%
- Uses 100 decision trees (n_estimators=100) to reduce overfitting
- Captures non-linear relationships between pollutants that simpler models like Linear Regression miss
- Adds realistic variation to future predictions to simulate real-world uncertainty

The ML logic is fully separated into `ml_model.py` so it can be upgraded independently — for example, by swapping in a time-series model like LSTM for more accurate seasonal prediction.

---

## Data Sources

The current version uses a curated sample dataset (`dataset.csv`) containing historical air quality readings for five major Delhi zones across different seasons including the critical October–November stubble burning period. The dataset includes:

- **Date** — daily readings from 2020
- **City and Area** — zone-level granularity
- **PM2.5, PM10, NO2, SO2** — key pollutant concentrations in µg/m³
- **AQI** — calculated Air Quality Index
- **Source** — labelled pollution source category

Future versions will connect to the **Central Pollution Control Board (CPCB) API** and **OpenAQ** for live real-time data feeds.

---

## API Endpoints

HawaHawa exposes four REST API endpoints built with Django REST Framework, making the data available for integration with other applications, mobile apps, or research tools.

| Endpoint | Method | Description |
|---|---|---|
| /api/current/ | GET | Returns current AQI, PM2.5, PM10, NO2, SO2 and source |
| /api/predict/ | GET | Returns ML-predicted AQI for next 7 days |
| /api/zones/ | GET | Returns pollution profile for each Delhi zone |
| /api/source/ | GET | Classifies pollution source from given pollutant values |

The `/api/source/` endpoint accepts query parameters: `pm25`, `pm10`, `no2`, `so2` — making it usable as a standalone classifier for any dataset.

---

## Project Structure
```
hawahawa/
├── manage.py
├── dataset.csv
├── requirements.txt
├── README.md
├── hawahawa/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── dashboard/
    ├── views.py
    ├── models.py
    ├── urls.py
    ├── ml_model.py
    ├── apps.py
    └── templates/
        └── dashboard/
            └── home.html
```


---

## Future Roadmap

- Connect to live CPCB and OpenAQ APIs for real-time data
- Add Streamlit simulation with wind flow animation (Punjab → Delhi)
- 3D globe intro using Three.js zooming into Delhi
- Interactive heatmap showing zone-level pollution on a real map (Leaflet.js)
- LSTM time-series model for more accurate seasonal prediction
- Alert system (SMS/email) when AQI crosses dangerous thresholds
- Mobile-responsive PWA version

---

## About

Built for a hackathon with the goal of making Delhi's air pollution data understandable, actionable, and accessible to everyone — from a student checking if it is safe to go outside, to a city planner deciding where to plant the next urban forest.
