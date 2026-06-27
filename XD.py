
import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                               QTextEdit, QGroupBox, QFormLayout)
from PySide6.QtCore import Qt

# --- LÓGICA DE AUDITORÍA PENAL ---
class PenalEngine:
    @staticmethod
    def auditar_pena(min_p, max_p, agravantes, atenuantes, pretension):
        valor_tercio = (max_p - min_p) / 3
        
        # Determinar rangos legales
        if agravantes > atenuantes:
            rango = (max_p - valor_tercio, max_p)
            tipo = "Tercio Superior"
        elif atenuantes > agravantes:
            rango = (min_p, min_p + valor_tercio)
            tipo = "Tercio Inferior"
        else:
            rango = (min_p + valor_tercio, max_p - valor_tercio)
            tipo = "Tercio Medio"
        
        # Auditoría de pretensión
        es_valido = rango[0] <= pretension <= rango[1]
        estado = "VÁLIDA (Dentro del marco)" if es_valido else "INVÁLIDA (Excede marco legal)"
        
        return f"--- REPORTE DE AUDITORÍA PENAL ---\n" \
               f"Sistema: {tipo}\n" \
               f"Rango Legal: {rango[0]:.2f} a {rango[1]:.2f} años.\n" \
               f"Pretensión ingresada: {pretension} años.\n" \
               f"Estado: {estado}"

# --- INTERFAZ GRÁFICA MODERNA ---
class PenalMindUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PenalMind | Auditor de Penas (V 1.0)")
        self.resize(750, 600)
        self.setStyleSheet("background-color: #1e1e1e; color: #ffffff; font-family: 'Segoe UI';")
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        box = QGroupBox("Cálculo y Auditoría de Pretensión")
        form = QFormLayout(box)
        
        self.min_i = QLineEdit("6"); self.max_i = QLineEdit("12")
        self.agr_i = QLineEdit("0"); self.ate_i = QLineEdit("0")
        self.pret_i = QLineEdit("7") # Lo que pide el abogado
        
        form.addRow("Mínimo Legal:", self.min_i)
        form.addRow("Máximo Legal:", self.max_i)
        form.addRow("Agravantes:", self.agr_i)
        form.addRow("Atenuantes:", self.ate_i)
        form.addRow("Pretensión del Fiscal/Defensa:", self.pret_i)
        
        layout.addWidget(box)
        
        btn = QPushButton("AUDITAR PRETENSIÓN PUNITIVA")
        btn.setStyleSheet("background-color: #007acc; color: white; padding: 12px; font-weight: bold;")
        btn.clicked.connect(self.ejecutar)
        layout.addWidget(btn)
        
        self.resultado = QTextEdit()
        self.resultado.setReadOnly(True)
        layout.addWidget(self.resultado)

    def ejecutar(self):
        try:
            res = PenalEngine.auditar_pena(
                float(self.min_i.text()), float(self.max_i.text()),
                int(self.agr_i.text()), int(self.ate_i.text()),
                float(self.pret_i.text())
            )
            self.resultado.setPlainText(res)
        except:
            self.resultado.setPlainText("Error: Revise los datos ingresados.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PenalMindUI()
    window.show()
    sys.exit(app.exec())