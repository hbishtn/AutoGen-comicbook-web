from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import LoginForm

urlpatterns = [
    path('login/',    auth_views.LoginView.as_view(
                          template_name='users/login.html',
                          authentication_form=LoginForm
                      ), name='login'),
    path('logout/',   views.logout_view, name='logout'),
    path('register/', views.register_view,             name='register'),
]