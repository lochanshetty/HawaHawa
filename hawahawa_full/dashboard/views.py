from django.shortcuts import render
from django.http import JsonResponse
from datetime import datetime
import json

from .ml_model import (
    predict_for_date_area, predict_all_zones, predict_neighbouring_states,
    get_wind_data, get_historical_trend, get_pollutant_breakdown,
    get_source_classification,
    DELHI_ZONES, POLLUTANT_COLORS, AQI_CATEGORIES,
)


# ── Pages ─────────────────────────────────────────────────────────────────────
def home(request):
    today = datetime.now().strftime("%Y-%m-%d")
    areas = list(DELHI_ZONES.keys())
    return render(request, 'dashboard/home.html', {
        'today': today,
        'areas': areas,
        'aqi_categories': AQI_CATEGORIES,
    })


# ── REST API ──────────────────────────────────────────────────────────────────
def api_current(request):
    """GET /api/current/?date=YYYY-MM-DD&area=Name — AQI + wind for one zone."""
    date_str = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    area     = request.GET.get('area', 'Anand Vihar')
    try:
        result = predict_for_date_area(date_str, area)
        result['wind'] = get_wind_data(date_str)
        result['source'] = get_source_classification(date_str, area)
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def api_predict(request):
    """GET /api/predict/?date=YYYY-MM-DD&area=Name — alias for current."""
    return api_current(request)


def api_zones(request):
    """GET /api/zones/?date=YYYY-MM-DD — all Delhi zones + neighbouring states."""
    date_str = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    try:
        return JsonResponse({
            'zones':  predict_all_zones(date_str),
            'states': predict_neighbouring_states(date_str),
            'wind':   get_wind_data(date_str),
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def api_pollutants(request):
    """GET /api/pollutants/?date=YYYY-MM-DD&area=Name — colour-coded pollutant breakdown."""
    date_str = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    area     = request.GET.get('area', 'Anand Vihar')
    try:
        polls, aqi, category, color = get_pollutant_breakdown(date_str, area)
        return JsonResponse({'pollutants': polls, 'aqi': aqi, 'category': category, 'color': color})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def api_trend(request):
    """GET /api/trend/?area=Name — 30-day historical AQI trend."""
    area = request.GET.get('area', 'Anand Vihar')
    try:
        return JsonResponse({'trend': get_historical_trend(area), 'area': area})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


def api_source(request):
    """GET /api/source/?date=YYYY-MM-DD&area=Name — pollution source classification."""
    date_str = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    area     = request.GET.get('area', 'Anand Vihar')
    try:
        return JsonResponse(get_source_classification(date_str, area))
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
