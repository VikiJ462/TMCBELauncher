import os
import sys
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QHBoxLayout,
    QVBoxLayout, QLabel, QSpacerItem, QSizePolicy, QComboBox
)
from PyQt5.QtCore import QUrl
from PyQt5.QtWebEngineWidgets import QWebEngineView


class MinecraftLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TMCBELauncher")
        self.setGeometry(100, 100, 1000, 700)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Web nahoře
        self.web_view = QWebEngineView()
        self.web_view.setUrl(QUrl("https://vikij462.github.io/minecraft-unofficial-news-api/"))
        layout.addWidget(self.web_view, stretch=5)

        # Spodní lišta
        bottom_layout = QHBoxLayout()

        # Combo box pro výběr verze
        self.version_combo = QComboBox()
        self.version_combo.addItems(["Latest Release", "Latest Preview"])
        bottom_layout.addWidget(QLabel("Select Version:"))
        bottom_layout.addWidget(self.version_combo)

        # Mezera mezi combo boxem a tlačítky
        bottom_layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        # Launch tlačítko
        launch_btn = QPushButton("Launch Minecraft")
        launch_btn.setStyleSheet("background-color: green; color: white; font-weight: bold; padding: 6px;")
        launch_btn.clicked.connect(self.launch_minecraft)
        bottom_layout.addWidget(launch_btn)

        # Mods tlačítko
        mods_btn = QPushButton("Mods")
        mods_btn.setStyleSheet("background-color: orange; color: black; font-weight: bold; padding: 6px;")
        mods_btn.clicked.connect(self.open_mods_page)
        bottom_layout.addWidget(mods_btn)

        # Mezera mezi tlačítky a ikonou
        bottom_layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

        # Tlačítko se složkou (emoji)
        folder_btn = QPushButton("📁")
        folder_btn.setToolTip("Otevřít složku .minecraft_bedrock")
        folder_btn.clicked.connect(self.open_minecraft_folder)
        folder_btn.setStyleSheet("font-size: 20px;")  # zvětšení emoji pokud chceš
        bottom_layout.addWidget(folder_btn)

        layout.addLayout(bottom_layout, stretch=0)

        self.setLayout(layout)

    def launch_minecraft(self):
        choice = self.version_combo.currentText()
        try:
            if choice == "Latest Release":
                os.system('start explorer "shell:AppsFolder\\Microsoft.MinecraftUWP_8wekyb3d8bbwe!App"')
            elif choice == "Latest Preview":
                os.system('start explorer "shell:AppsFolder\\Microsoft.MinecraftWindowsBeta_8wekyb3d8bbwe!App"')
        except Exception as e:
            print(f"Failed to launch Minecraft: {e}")

    def open_mods_page(self):
        webbrowser.open("https://mcbuild.org/mods/")

    def open_minecraft_folder(self):
        path = os.path.expandvars(r"%APPDATA%\.minecraft_bedrock")
        os.system(f'start "" "{path}"')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MinecraftLauncher()
    window.show()
    sys.exit(app.exec_())
