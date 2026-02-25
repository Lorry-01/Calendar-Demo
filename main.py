import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton, 
                               QVBoxLayout, QWidget, QTextEdit, QLabel)

import secret_parser 

class CalendarApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calendar Demo (1)")
        self.resize(450, 300)

        #core part
        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText("pause the text or screenshot about deadline")
        
        self.parse_btn = QPushButton("Start")
        
        self.result_label = QLabel("Waiting...")
        self.result_label.setStyleSheet("color: blue; font-weight: bold;")

        # 2. layout management
        layout = QVBoxLayout()
        layout.addWidget(self.text_input)
        layout.addWidget(self.parse_btn)
        layout.addWidget(self.result_label)

        # 3. Set cemtral window
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # 4. signal and slot
        self.parse_btn.clicked.connect(self.on_parse_clicked)

    def on_parse_clicked(self): 
        # work after click
        # get input
        raw_text = self.text_input.toPlainText()
        
        if not raw_text.strip():
            self.result_label.setText("Please text")
            return
            
        # get the code from core code
        result = secret_parser.parse_text(raw_text)
        
        # show the result
        self.result_label.setText(f"black box result: {result}")

if __name__ == "__main__":
    #engine
    app = QApplication(sys.argv)
    
    
    window = CalendarApp()
    window.show()
    
    sys.exit(app.exec())