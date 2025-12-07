class Paciente:
    def __init__(self, nombre, id_paciente, edad, bpm=0, spo2=0, temperatura=0.0):
        # Atributos [cite: 33]
        self._nombre = nombre
        self._id = id_paciente
        self._edad = edad
        self._bpm = bpm
        self._spo2 = spo2
        self._temperatura = temperatura

    # Getters y Setters (solo se muestra un par como ejemplo) 
    @property
    def bpm(self):
        return self._bpm

    @bpm.setter
    def bpm(self, valor):
        self._bpm = valor
    
    # ... otros getters y setters

    def calcular_riesgo(self):
        """Retorna un estado (Normal, Alerta, Crítico) basado en reglas biomédicas. [cite: 36]"""
        # Reglas Biomédicas simples de ejemplo [cite: 36]
        if self._spo2 < 90:
            return "Crítico"
        elif self._spo2 < 94 or self._bpm > 100:
            return "Alerta"
        else:
            return "Normal"

    def to_list(self):
        """Retorna los atributos como una lista para la tabla."""
        return [
            str(self._id), 
            self._nombre, 
            str(self._edad), 
            str(self._bpm), 
            str(self._spo2), 
            f"{self._temperatura:.1f}", 
            self.calcular_riesgo()
        ]