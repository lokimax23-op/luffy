from django.urls import path
from . import views

urlpatterns = [
    path("healthz/", views.healthz, name="healthz"),
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("verify-email/<str:token>/", views.verify_email, name="verify_email"),
    path("track/<int:pk>/", views.track_detail, name="track_detail"),
    path("upload/", views.upload_track, name="upload"),
    path("track/<int:pk>/like/", views.toggle_like, name="toggle_like"),
]
