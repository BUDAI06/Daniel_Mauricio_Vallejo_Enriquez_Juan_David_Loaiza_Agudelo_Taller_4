import random
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox
# Se asume que 'paciente.py' y 'main_window.py' están en sus respectivas rutas.
from model.paciente import Paciente 
from view.main_window import BioMonitorView 


class MonitorController:
    """
    Clase Controladora (C de MVC). 
    Actúa como intermediario entre la Vista (BioMonitorView) y el Modelo (Paciente).
    """
    def __init__(self, view: BioMonitorView):
        self.view = view
        self.pacientes = {}  
        self.connect_events()

    def connect_events(self):
        """Conecta los eventos de la Vista (botones, selección de tabla) con los métodos del Controlador."""
        
        self.view.btn_registrar.clicked.connect(self.handle_registro)
        
        # CORRECCIÓN: Usamos el nombre correcto 'tbl_pacientes'
        self.view.tbl_pacientes.itemSelectionChanged.connect(self.handle_table_selection)
        
        self.view.btn_simular.clicked.connect(self.handle_simulacion)


    def handle_registro(self):
        """
        Maneja el registro/actualización de un paciente.
        """
        data = self.view.get_registro_data()
        
        # Chequeo de campos vacíos obligatorios
        campos_numericos_esenciales = ['bpm', 'spo2', 'temp', 'id', 'edad', 'nombre']
        for campo in campos_numericos_esenciales:
            if not data.get(campo) or data[campo].strip() == "":
                QMessageBox.warning(self.view, "Error de Datos", 
                                    f"El campo '{campo.upper()}' no puede estar vacío.")
                return 

        try: 
            # Conversión segura
            bpm = int(data['bpm'])
            spo2 = int(data['spo2'])
            temp = float(data['temp'])
            edad = int(data['edad'])
            id_paciente = data['id'].strip()
            nombre = data['nombre'].strip()
            
            # Validar rangos médicos básicos 
            if not (1 <= bpm <= 200) or not (50 <= spo2 <= 100) or not (30 <= temp <= 45):
                raise ValueError("Verifique que BPM (1-200), SpO2 (50-100) y Temperatura (30-45) estén en rangos realistas.")

            # Crear o actualizar Paciente
            if id_paciente not in self.pacientes:
                paciente = Paciente(nombre, id_paciente, edad, bpm, spo2, temp)
                self.pacientes[id_paciente] = paciente
                mensaje = "Paciente registrado correctamente."
            else:
                paciente = self.pacientes[id_paciente]
                paciente.nombre = nombre
                paciente.edad = edad
                paciente.bpm = bpm
                paciente.spo2 = spo2
                paciente.temperatura = temp
                mensaje = "Signos vitales actualizados correctamente."

            # Actualizar la Vista
            self.update_pacientes_table()
            self.view.clear_registro_form()
            QMessageBox.information(self.view, "Éxito", mensaje)

        except ValueError as e:
            QMessageBox.warning(self.view, "Error de Formato", f"Error en el formato de datos: {e}")
        except Exception as e:
            QMessageBox.critical(self.view, "Error Inesperado", f"Ocurrió un error general: {e}")


    def update_pacientes_table(self):
        """Actualiza el QTableWidget con los datos de todos los pacientes del Modelo."""
        # CORRECCIÓN: Usamos el nombre correcto 'tbl_pacientes'
        table = self.view.tbl_pacientes 
        table.setRowCount(len(self.pacientes))
        table.setColumnCount(7) 
        table.setHorizontalHeaderLabels(['ID', 'Nombre', 'Edad', 'BPM', 'SpO2', 'Temp', 'Riesgo'])

        row = 0
        for paciente in self.pacientes.values():
            for col, item_data in enumerate(paciente.to_list()):
                item = QTableWidgetItem(item_data)
                table.setItem(row, col, item)
                
            row += 1


    def handle_table_selection(self):
        """Maneja la selección de la tabla y actualiza el Panel de Detalles."""
        # CORRECCIÓN: Usamos el nombre correcto 'tbl_pacientes'
        selected_items = self.view.tbl_pacientes.selectedItems() 
        if selected_items:
            id_seleccionado = self.view.tbl_pacientes.item(selected_items[0].row(), 0).text()
            paciente = self.pacientes.get(id_seleccionado)
            
            if paciente:
                self.view.update_detalle_panel(paciente)


    def handle_simulacion(self):
        """
        Funcionalidad Extra: Simula nuevos signos vitales aleatorios.
        """
        # CORRECCIÓN: Usamos el nombre correcto 'tbl_pacientes'
        selected_items = self.view.tbl_pacientes.selectedItems()
        if selected_items:
            id_seleccionado = self.view.tbl_pacientes.item(selected_items[0].row(), 0).text()
            paciente = self.pacientes.get(id_seleccionado)
            
            if paciente:
                paciente.bpm = random.randint(55, 130)   
                paciente.spo2 = random.randint(80, 100) 
                paciente.temperatura = round(random.uniform(36.0, 39.5), 1) 
                
                self.update_pacientes_table()
                self.view.update_detalle_panel(paciente)
                QMessageBox.information(self.view, "Simulación Exitosa", 
                                        f"Signos vitales de {paciente._nombre} simulados y actualizados. Riesgo: {paciente.calcular_riesgo()}")
        else:
            QMessageBox.warning(self.view, "Atención", "Seleccione un paciente para simular sus signos vitales.")