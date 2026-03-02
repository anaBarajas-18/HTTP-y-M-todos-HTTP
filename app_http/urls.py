from django.urls import path
from . import views

urlpatterns = [
    path('tareas/', views.manejar_tareas, name='lista_tareas'),
    path('tareas/<int:tarea_id>/', views.manejar_tarea_detalle, name='detalle_tarea'),
]