from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow

# Carga el archivo .ui generado por Qt Designer
Ui_MainWindow, QtBaseClass = uic.loadUiType("view/main_window.ui")

class BioMonitorView(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

    # Métodos para obtener datos del formulario
    def get_registro_data(self):
        data = {
            'nombre': self.txt_nombre.text(),
            'id': self.txt_id.text(),
            'edad': self.txt_edad.text(),
            'bpm': self.txt_bpm.text(),
            'spo2': self.txt_spo2.text(),
            'temp': self.txt_temperatura.text()
        }
        return data

    # Métodos para actualizar la vista
    def clear_registro_form(self):
        # Limpia todos los campos después de un registro exitoso
        self.txt_nombre.clear()
        self.txt_id.clear()
        # ... limpiar otros campos

    def set_alerta_style(self, riesgo):
        # Cambia el color del Panel de Detalles según el riesgo 
        if riesgo == "Crítico":
            color = "background-color: #f44336; color: white;" # Rojo
        elif riesgo == "Alerta":
            color = "background-color: #ff9800; color: black;" # Naranja
        else:
            color = "background-color: #4caf50; color: white;" # Verde
        
        self.lbl_estado_riesgo.setStyleSheet(color)
        self.lbl_estado_riesgo.setText(riesgo)
        

    def update_detalle_panel(self, paciente):
        # ¡CORRECCIÓN AQUÍ! Cambiar self.lbl_paciente_seleccionado por self.lbl_pasciente_seleccionado
        self.lbl_pasciente_seleccionado.setText(f"Paciente: {paciente._nombre} (ID: {paciente._id})")
        
        # Aquí puedes añadir más detalles
        self.set_alerta_style(paciente.calcular_riesgo())