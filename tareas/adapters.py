class TareaViewAdapter:
    def convertir(self, tarea):
        return{
            "id": tarea.id,
            "titulo": tarea.titulo,
            "descripcion": tarea.descripcion,
            "estado": "completada" if tarea.completada else "pendiente",
        }