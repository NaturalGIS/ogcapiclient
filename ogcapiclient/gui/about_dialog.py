"""About dialog."""

import os

from qgis.gui import QgsGui
from qgis.PyQt import uic
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtGui import QDesktopServices
from qgis.PyQt.QtWidgets import QDialogButtonBox, QWidget

PLUGIN_PATH = os.path.split(os.path.dirname(__file__))[0]
WIDGET, BASE = uic.loadUiType(os.path.join(PLUGIN_PATH, "ui", "about_dialog.ui"))


class OgcApiClientAboutDialog(BASE, WIDGET):
    def __init__(self, parent: QWidget = None) -> None:
        super().__init__(parent)
        self.setupUi(self)

        QgsGui.instance().enableAutoGeometryRestore(self)

        html = self.tr(
            "<p>Conceptualized by The Navigator Company</p>"
            "<p>This plugin was developed under the Mobilizing Agenda TransForm, as part of the project P1.7. Advances in Geographical Databases for forestry.</p>"
            "<p>Funded by the Portuguese Recovery and Resilience Plan (PRR) and by the European Union through the NextGenerationEU fund.</p><br/>"
        )
        html += f"<img src='{os.path.join(PLUGIN_PATH, 'icons', 'logos.png')}' height=64></img>"
        self.textEdit.setHtml(html)

        self.buttonBox.helpRequested.connect(self.open_help)
        self.buttonBox.rejected.connect(self.reject)

    def reject(self):
        super().reject()

    def open_help(self) -> None:
        QDesktopServices.openUrl(
            QUrl.fromLocalFile(os.path.join(PLUGIN_PATH, "ogcapiclient.pdf"))
        )
