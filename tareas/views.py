from django.http import JsonResponse
from django.shortcuts import render, redirect
from .repositories import TareaRepository
from .services import TareaService
from .adapters import TareaViewAdapter
from .configuracion import ConfiguracionApp

# Instancias de las capas (se crean una vez al cargar el modulo)
repository = TareaRepository()       # Crea la instancia del repositorio
service = TareaService(repository)   # Inyecta el repositorio en el servicio
adapter = TareaViewAdapter()         # Crea la instancia del adaptador de salida
configuracion = ConfiguracionApp()   # Obtiene la configuracion unica de la aplicacion

def listar_tareas(request):  # Vista principal que muestra todas las tareas
    tareas = service.listar()  # Solicita las tareas a la capa de servicio
    return render(request, 'tareas/lista.html', {
        'tareas': tareas,
        'app': configuracion.nombre,
    })

def crear_tarea(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        prioridad = request.POST.get('prioridad', 'media')  # Captura la prioridad
        if titulo:
            service.crear(titulo, descripcion, prioridad)   # Pasa prioridad al servicio
        return redirect('listar_tareas')
    return render(request, 'tareas/formulario.html', {'app': configuracion.nombre})


def completar_tarea(request, tarea_id):  # Vista para marcar una tarea como completada
    service.completar(tarea_id)
    return redirect('listar_tareas')

def tareas_api(request):  # Vista que devuelve las tareas en formato JSON
    tareas = service.listar()
    datos = [adapter.convertir(t) for t in tareas]  # Convierte cada tarea con el Adapter
    return JsonResponse({'tareas': datos})

def tareas_pendientes(request):  # Vista para mostrar solo tareas pendientes
    tareas = service.listar_pendientes()
    return render(request, 'tareas/lista.html', {
        'tareas': tareas,
        'app': configuracion.nombre,
        'titulo_seccion': 'Tareas Pendientes',
    })