from django.urls import path
from . import views

app_name = "immigration"
urlpatterns = [path("", views.overview, name="overview")]
