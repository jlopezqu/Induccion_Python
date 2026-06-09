from .factories import TareaFactory

class TareaService:
    def __init__(self, repository):
        self.repository = repository
    
    def listar(self):
        return self.repository.listar_todas()
    
    def listar_pendientes(self):
        return self.repository.listar_pendientes()
    
    def crear(self, titulo, descripcion="", prioridad="media"):    
        tarea = TareaFactory.crear(titulo, descripcion, prioridad)
        return self.repository.guardar(tarea)
    
    def completar(self, tarea_id):
        tarea = self.repository.obtener_por_id(tarea_id)
        tarea.completada = True
        return self.repository.guardar(tarea)
    
    def eliminar(self, tarea_id):
        tarea = self.repository.obtener_por_id(tarea_id)
        return self.repository.eliminar(tarea)