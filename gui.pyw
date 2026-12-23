import os, sys
if sys.stdout is None:  # .pyw has no console
    sys.stdout = sys.stderr = open(os.devnull, "w")
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
                               QVBoxLayout, QHBoxLayout)
from ultralytics import YOLOE

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Object Detection")
        self.resize(950, 700)
        self.model = YOLOE("yoloe-11s-seg-pf.pt")
        self.cap = None

        self.video = QLabel("Press Start to open the camera")
        self.video.setAlignment(Qt.AlignCenter)
        self.video.setMinimumSize(640, 480)

        start = QPushButton("Start Camera")
        stop = QPushButton("Stop")
        start.clicked.connect(self.start)
        stop.clicked.connect(self.stop)

        buttons = QHBoxLayout()
        buttons.addWidget(start)
        buttons.addWidget(stop)
        layout = QVBoxLayout(self)
        layout.addWidget(self.video, 1)
        layout.addLayout(buttons)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)

    def start(self):
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)
            self.timer.start(30)

    def stop(self):
        self.timer.stop()
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        self.video.setText("Press Start to open the camera")

    def update_frame(self):
        ok, frame = self.cap.read()
        if not ok:
            return
        result = self.model.predict(frame, conf=0.3, verbose=False)[0]
        rgb = cv2.cvtColor(result.plot(), cv2.COLOR_BGR2RGB)
        h, w, _ = rgb.shape
        image = QImage(rgb.data, w, h, 3 * w, QImage.Format_RGB888)
        self.video.setPixmap(QPixmap.fromImage(image).scaled(
            self.video.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))

    def closeEvent(self, event):
        self.stop()
        event.accept()

app = QApplication(sys.argv)
app.setStyleSheet("""
    QWidget { background: #1e1e2e; color: white; font-size: 16px; }
    QPushButton { background: #2563eb; padding: 12px; border-radius: 8px; }
    QPushButton:hover { background: #1d4ed8; }
""")
window = Window()
window.show()
sys.exit(app.exec())