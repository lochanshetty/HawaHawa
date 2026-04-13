from django.urls import path
from . import views

urlpatterns = [
    path('',                views.home,           name='home'),
    path('api/current/',    views.api_current,    name='api_current'),
    path('api/predict/',    views.api_predict,    name='api_predict'),
    path('api/zones/',      views.api_zones,      name='api_zones'),
    path('api/pollutants/', views.api_pollutants, name='api_pollutants'),
    path('api/trend/',      views.api_trend,      name='api_trend'),
    path('api/source/',     views.api_source,     name='api_source'),
]
