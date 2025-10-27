from django.urls import path
from . import views

urlpatterns = [
    # players
    path('players/', views.player_list, name='player_list'),
    path('players/create/', views.player_create, name='player_create'),
    path('players/update/<int:pk>/', views.player_update, name='player_update'),
    path('players/delete/<int:pk>/', views.player_delete, name='player_delete'),

    # sessions
    path('sessions/', views.session_list, name='session_list'),
    path('sessions/create/', views.session_create, name='session_create'),
    path('sessions/update/<int:pk>/', views.session_update, name='session_update'),
    path('sessions/delete/<int:pk>/', views.session_delete, name='session_delete'),

    # play page
    path('', views.play, name='play'),
    
     path('play/', views.play_page, name='play_page'),

  
]

