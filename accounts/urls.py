from django.urls import path
from .views import (
    CustomLoginView,
    CustomLogoutView,
    ProfileUpdateView,
    ProfileDetailView,
    SignUpView,
)

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("perfil/editar/", ProfileUpdateView.as_view(), name="editar_perfil"),
    path("perfil/", ProfileDetailView.as_view(), name="perfil"),

]




