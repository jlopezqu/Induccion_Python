from .models import Tarea

class TareaFactory:
    @staticmethod # permite usar el método sin necesidad de crear una instancia de la clase, lo que es útil para funciones de fábrica que no dependen del estado de la clase
    def crear(titulo, descripcion="", prioridad='media'):
        return Tarea(
            titulo=titulo,
            descripcion=descripcion,
            completada=False,
            prioridad=prioridad,
        )