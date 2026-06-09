from .models import Tarea

class TareaRepository:
    def listar_todas(self):
        return Tarea.objects.all().order_by("-creada_en")
    
    def listar_pendientes(self):
        return Tarea.objects.filter(completada=False).order_by('-creada_en')
    
    def obtener_por_id(self, tarea_id):
        return Tarea.objects.get(id=tarea_id)
    
    def guardar(self, tarea):
        tarea.save()
        return tarea
    
    def eliminar(self, tarea):
        tarea.delete()
        return True
    