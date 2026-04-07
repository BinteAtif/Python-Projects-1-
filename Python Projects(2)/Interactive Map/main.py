import sys
import folium
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QPushButton
)
from PyQt5.QtWebEngineWidgets import QWebEngineView


class MapApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interactive Map GUI")
        self.setGeometry(100, 100, 1000, 700)

        self.marker_count = 0

        # Central widget
        self.central_widget = QWidget()
        self.layout = QVBoxLayout(self.central_widget)

        # Button
        self.button = QPushButton("Add Marker")
        self.button.clicked.connect(self.add_marker)
        self.layout.addWidget(self.button)

        # Web view
        self.web_view = QWebEngineView()
        self.layout.addWidget(self.web_view)

        self.setCentralWidget(self.central_widget)

        # Initial map
        self.create_map()

    def create_map(self):
        self.map = folium.Map(
            location=[51.5074, -0.1278],
            zoom_start=10
        )

        self.map.save("map.html")
        self.web_view.load("file:///map.html")

    def add_marker(self):
        # Slight offset for demonstration
        lat = 51.5074 + (self.marker_count * 0.01)
        lon = -0.1278 + (self.marker_count * 0.01)

        folium.Marker(
            location=[lat, lon],
            popup=f"Marker {self.marker_count + 1}"
        ).add_to(self.map)

        self.marker_count += 1
        self.map.save("map.html")
        self.web_view.reload()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MapApp()
    window.show()
    sys.exit(app.exec_())
