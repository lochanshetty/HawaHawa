# HawaHawa 🌬️ — Delhi AQI Intelligence Dashboard

A complete Django-based air pollution dashboard with ML prediction, interactive map, wind tracking, and pollutant analysis.

## Features

| Feature | Description |
|---|---|
| 🔮 Future AQI Prediction | Pick any future date → instant AQI prediction per zone |
| 🗺️ Interactive Map | Delhi zones + 5 neighbouring states, colour-coded by AQI (Leaflet) |
| 🌀 Wind Direction | Animated compass + map arrow with seasonal wind patterns |
| 🧪 Pollutant Bars | PM2.5, PM10, NO2, SO2 with colour-coded health levels |
| 📈 Historical Trend | 30-day AQI chart (Chart.js) |
| 📅 7-Day Forecast | Rolling 7-day AQI forecast for selected zone |
| 🏭 Pollution Source | Classification: Vehicular / Industrial / Stubble / Mixed |
| 💡 Health Advice | Context-aware health recommendation per AQI category |
| 🖱️ Click-to-select | Click any map marker to update the sidebar for that zone |

## Quick Start

### 1 — Create virtual environment
```bash
python -m venv hawahawa_env
```

### 2 — Activate virtual environment
```bash
# Windows
hawahawa_env\Scripts\activate

# Mac / Linux
source hawahawa_env/bin/activate
```

### 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### 4 — Run migrations
```bash
python manage.py migrate
```

### 5 — Start server
```bash
python manage.py runserver
```

### 6 — Open in browser
```
http://127.0.0.1:8000/
```

## API Endpoints

| Endpoint | Params | Returns |
|---|---|---|
| `/api/current/` | `date`, `area` | AQI + wind + source for one zone |
| `/api/predict/` | `date`, `area` | Alias for `/api/current/` |
| `/api/zones/` | `date` | All Delhi zones + neighbouring states |
| `/api/pollutants/` | `date`, `area` | Colour-coded PM2.5, PM10, NO2, SO2 |
| `/api/trend/` | `area` | 30-day historical AQI |
| `/api/source/` | `date`, `area` | Pollution source classification |

## Project Structure
```
hawahawa/
├── manage.py
├── dataset.csv
├── requirements.txt
├── README.md
├── db.sqlite3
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
