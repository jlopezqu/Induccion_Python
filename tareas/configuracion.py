class ConfiguracionApp:
    _instancia = None
    
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.nombre = "Gestor de Tareas Modular"
        return cls._instancia