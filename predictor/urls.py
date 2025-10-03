# predictor/urls.py

# predictor/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.predict_view, name='home'),
    path('predict/', views.predict_view, name='predict_view'), # You'll need a separate URL for the form submission
]