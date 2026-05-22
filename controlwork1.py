import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

class StateApp(QWidget):
    def __init__(self):
        super().__init__()
        self.is_active = False
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Состояние")
        self.setFixedSize(300, 200)

        self.label = QLabel("Состояние: выключено")
        self.btn = QPushButton("Включить")
        self.btn.clicked.connect(self.change_state)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.btn)
        self.setLayout(layout)

    def change_state(self):
        self.is_active = not self.is_active
        if self.is_active:
            self.label.setText("Состояние: включено")
            self.btn.setText("Выключить")
        else:
            self.label.setText("Состояние: выключено")
            self.btn.setText("Включить")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StateApp()
    window.show()
    sys.exit(app.exec())