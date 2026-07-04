from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('section/<str:section_name>/', views.section_view, name='section'),
    path('story/<int:story_id>/', views.story_view, name='story'),
    path('bookmark/<int:story_id>/',     views.toggle_bookmark,  name='toggle_bookmark'),
    path('profile/',                     views.profile_view,     name='profile'),
]