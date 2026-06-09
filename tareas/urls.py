from django.urls import path
from . import views

urlpatterns = [
    path('',    views.listar_tareas,    name='listar_tareas'),
    path('nueva/',   views.crear_tarea, name='crear_tarea'),
    path('completar/<int:tarea_id>/', views.completar_tarea, name='completar_tarea'),
    path('api/',    views.tareas_api, name='tareas_api'),
    path('pendientes/', views.tareas_pendientes, name='tareas_pendientes'),
]
