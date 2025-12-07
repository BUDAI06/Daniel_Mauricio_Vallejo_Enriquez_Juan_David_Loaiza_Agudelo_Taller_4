import sys
from PyQt5.QtWidgets import QApplication
from view.main_window import BioMonitorView
from controller.monitor_controller import MonitorController

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # 1. Crear la Vista
    view = BioMonitorView()
    
    # 2. Crear el Controlador y pasarle la Vista
    controller = MonitorController(view)
    
    # 3. Mostrar la Ventana
    view.show()
    
    sys.exit(app.exec_())