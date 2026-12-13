from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.loginView, name='login'),
    path('logout', views.logoutView, name='logout'),
    path('add/', views.addNote, name='add_note'),
    path('delete/<int:note_id>/', views.deleteNote, name='delete_note'),
    #path('debug-test/', views.debug_test),
]