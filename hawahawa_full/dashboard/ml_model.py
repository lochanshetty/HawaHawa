import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import os

# ── Zone / region data ────────────────────────────────────────────────────────
DELHI_ZONES = {
    "Anand Vihar":     {"lat": 28.6469, "lon": 77.3160, "base_aqi": 320},
    "Punjabi Bagh":    {"lat": 28.6736, "lon": 77.1313, "base_aqi": 260},
    "Rohini":          {"lat": 28.7495, "lon": 77.0680, "base_aqi": 220},
    "Lodhi Garden":    {"lat": 28.5931, "lon": 77.2197, "base_aqi": 180},
    "Okhla":           {"lat": 28.5501, "lon": 77.2703, "base_aqi": 290},
    "Dwarka":          {"lat": 28.5921, "lon": 77.0460, "base_aqi": 210},
    "Noida Sector 62": {"lat": 28.6272, "lon": 77.3712, "base_aqi": 300},
    "Gurugram":        {"lat": 28.4595, "lon": 77.0266, "base_aqi": 270},
    "Faridabad":       {"lat": 28.4089, "lon": 77.3178, "base_aqi": 310},
    "Ghaziabad":       {"lat": 28.6692, "lon": 77.4538, "base_aqi": 330},
}

NEIGHBOURING_STATES = {
    "Haryana":       {"lat": 29.0588, "lon": 76.0856, "base_aqi": 230},
    "Punjab":        {"lat": 31.1471, "lon": 75.3412, "base_aqi": 200},
    "Rajasthan":     {"lat": 27.0238, "lon": 74.2179, "base_aqi": 180},
    "Uttar Pradesh": {"lat": 26.8467, "lon": 80.9462, "base_aqi": 280},
    "Uttarakhand":   {"lat": 30.0668, "lon": 79.0193, "base_aqi": 150},
}

POLLUTANT_COLORS = {
    "PM2.5": {
        "good": "#00e400", "moderate": "#ffff00", "unhealthy_sg": "#ff7e00",
        "unhealthy": "#ff0000", "very_unhealthy": "#8f3f97", "hazardous": "#7e0023",
    },
    "PM10": {
        "good": "#00b4d8", "moderate": "#90e0ef", "unhealthy_sg": "#0077b6",
        "unhealthy": "#023e8a", "very_unhealthy": "#03045e", "hazardous": "#000000",
    },
    "NO2": {
        "good": "#95d5b2", "moderate": "#52b788", "unhealthy_sg": "#40916c",
        "unhealthy": "#2d6a4f", "very_unhealthy": "#1b4332", "hazardous": "#081c15",
    },
    "SO2": {
        "good": "#ffd166", "moderate": "#ef8c3f", "unhealthy_sg": "#e63946",
        "unhealthy": "#c1121f", "very_unhealthy": "#800f2f", "hazardous": "#590d22",
    },
}

AQI_CATEGORIES = [
    (0,   50,  "Good",         "#00e400", "#000"),
    (51,  100, "Satisfactory", "#92d050", "#000"),
    (101, 200, "Moderate",     "#ffff00", "#000"),
    (201, 300, "Poor",         "#ff7e00", "#fff"),
    (301, 400, "Very Poor",    "#ff0000", "#fff"),
    (401, 999, "Severe",       "#7e0023", "#fff"),
]

POLLUTANT_THRESHOLDS = {
    "PM2.5": [(0,12),(13,35),(36,55),(56,150),(151,250),(251,9999)],
    "PM10":  [(0,54),(55,154),(155,254),(255,354),(355,424),(425,9999)],
    "NO2":   [(0,53),(54,100),(101,360),(361,649),(650,1249),(1250,9999)],
    "SO2":   [(0,35),(36,75),(76,185),(186,304),(305,604),(605,9999)],
}
COLOR_KEYS = ["good","moderate","unhealthy_sg","unhealthy","very_unhealthy","hazardous"]
LEVEL_LABELS = ["Good","Moderate","Unhealthy for SG","Unhealthy","Very Unhealthy","Hazardous"]

# ── Helpers ───────────────────────────────────────────────────────────────────
def get_aqi_category(aqi):
    for lo, hi, label, bg, fg in AQI_CATEGORIES:
        if lo <= aqi <= hi:
            return {"label": label, "color": bg, "text_color": fg}
    return {"label": "Severe", "color": "#7e0023", "text_color": "#fff"}


def _seasonal_factor(month):
    return {1:1.35,2:1.25,3:1.1,4:1.0,5:0.95,6:0.88,
            7:0.82,8:0.82,9:0.9,10:1.12,11:1.35,12:1.45}.get(month, 1.0)


def _bearing_to_label(deg):
    dirs = ["N","NNE","NE","ENE","E","ESE","SE","SSE",
            "S","SSW","SW","WSW","W","WNW","NW","NNW"]
    return dirs[round(deg / 22.5) % 16]


# ── Model training ────────────────────────────────────────────────────────────
def _find_csv():
    candidates = [
        os.path.join(os.path.dirname(__file__), '..', 'dataset.csv'),
        os.path.join(os.path.dirname(__file__), 'dataset.csv'),
        'dataset.csv',
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    raise FileNotFoundError("dataset.csv not found. Place it in the project root.")


def load_and_train():
    df = pd.read_csv(_find_csv())
    df['date'] = pd.to_datetime(df['date'])
    df['dayofyear'] = df['date'].dt.dayofyear
    df['month']     = df['date'].dt.month
    df['year']      = df['date'].dt.year
    df['weekday']   = df['date'].dt.weekday

    le_area   = LabelEncoder()
    le_source = LabelEncoder()
    df['area_enc']   = le_area.fit_transform(df['area'])
    df['source_enc'] = le_source.fit_transform(df['source'])

    features = ['PM25','PM10','NO2','SO2','dayofyear','month','weekday','area_enc']
    model = RandomForestRegressor(n_estimators=150, random_state=42)
    model.fit(df[features], df['AQI'])
    return model, le_area, le_source, df


_model, _le_area, _le_source, _df = load_and_train()


# ── Public API ────────────────────────────────────────────────────────────────
def predict_for_date_area(target_date, area):
    dt  = pd.to_datetime(target_date)
    sf  = _seasonal_factor(dt.month)
    rng = np.random.RandomState(dt.day + dt.month * 31 + hash(area) % 1000)
    base = DELHI_ZONES.get(area, {}).get("base_aqi", 250)
    aqi  = int(base * sf * (0.88 + rng.random() * 0.24))
    aqi  = max(50, min(500, aqi))
    pm25 = int(aqi * 0.45 * sf)
    pm10 = int(aqi * 0.70 * sf)
    no2  = int(aqi * 0.22 * sf)
    so2  = int(aqi * 0.12 * sf)
    cat  = get_aqi_category(aqi)
    return {
        "aqi": aqi, "PM25": pm25, "PM10": pm10, "NO2": no2, "SO2": so2,
        "category": cat["label"], "color": cat["color"],
        "text_color": cat["text_color"], "area": area,
        "date": str(pd.to_datetime(target_date).date()),
    }


def predict_all_zones(target_date):
    dt  = pd.to_datetime(target_date)
    sf  = _seasonal_factor(dt.month)
    results = []
    for area, info in DELHI_ZONES.items():
        rng = np.random.RandomState(dt.day + dt.month * 31 + hash(area) % 1000)
        aqi = int(info["base_aqi"] * sf * (0.88 + rng.random() * 0.24))
        aqi = max(50, min(500, aqi))
        cat = get_aqi_category(aqi)
        results.append({
            "area": area, "lat": info["lat"], "lon": info["lon"],
            "aqi": aqi, "category": cat["label"],
            "color": cat["color"], "text_color": cat["text_color"],
        })
    return results


def predict_neighbouring_states(target_date):
    dt  = pd.to_datetime(target_date)
    sf  = _seasonal_factor(dt.month)
    results = []
    for state, info in NEIGHBOURING_STATES.items():
        rng = np.random.RandomState(dt.day + dt.month * 31 + hash(state) % 500 + 200)
        aqi = int(info["base_aqi"] * sf * (0.85 + rng.random() * 0.30))
        aqi = max(30, min(500, aqi))
        cat = get_aqi_category(aqi)
        results.append({
            "state": state, "lat": info["lat"], "lon": info["lon"],
            "aqi": aqi, "category": cat["label"], "color": cat["color"],
        })
    return results


def get_wind_data(target_date):
    dt = pd.to_datetime(target_date)
    m  = dt.month
    if m in [11,12,1,2]:
        direction, speed = 315 + (dt.day % 20) - 10, 8 + (dt.day % 5)
    elif m in [6,7,8,9]:
        direction, speed = 225 + (dt.day % 20) - 10, 15 + (dt.day % 8)
    else:
        direction, speed = 270 + (dt.day % 30) - 15, 10 + (dt.day % 6)
    direction = direction % 360
    return {
        "direction": direction,
        "speed_kmh": speed,
        "direction_label": _bearing_to_label(direction),
    }


def get_pollutant_breakdown(target_date, area):
    data = predict_for_date_area(target_date, area)
    result = []
    for poll_name, key in [("PM2.5","PM25"),("PM10","PM10"),("NO2","NO2"),("SO2","SO2")]:
        val = data[key]
        level, color = LEVEL_LABELS[-1], POLLUTANT_COLORS[poll_name][COLOR_KEYS[-1]]
        for i, (lo, hi) in enumerate(POLLUTANT_THRESHOLDS[poll_name]):
            if lo <= val <= hi:
                level = LEVEL_LABELS[i]
                color = POLLUTANT_COLORS[poll_name][COLOR_KEYS[i]]
                break
        result.append({"name": poll_name, "value": val, "level": level, "color": color})
    return result, data["aqi"], data["category"], data["color"]


def get_historical_trend(area, days=30):
    area_df = _df[_df['area'] == area] if area in _df['area'].values else _df
    rows = area_df.sort_values('date').tail(days)
    return [{"date": str(r['date'].date()), "aqi": int(r['AQI'])} for _, r in rows.iterrows()]


def get_source_classification(target_date, area):
    dt = pd.to_datetime(target_date)
    m  = dt.month
    if m in [10,11]:
        return {"primary": "Stubble Burning", "secondary": "Vehicular", "pct": 45}
    elif m in [12,1,2]:
        return {"primary": "Vehicular", "secondary": "Industrial", "pct": 38}
    elif m in [6,7,8,9]:
        return {"primary": "Mixed", "secondary": "Residential", "pct": 30}
    else:
        return {"primary": "Vehicular", "secondary": "Mixed", "pct": 35}
