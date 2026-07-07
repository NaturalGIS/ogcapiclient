"""OGC API connection dialog"""

import os

from qgis.core import QgsSettings
from qgis.gui import QgsGui
from qgis.PyQt import uic
from qgis.PyQt.QtWidgets import QDialog, QMessageBox, QWidget

PLUGIN_PATH = os.path.split(os.path.dirname(__file__))[0]
WIDGET, BASE = uic.loadUiType(
    os.path.join(PLUGIN_PATH, "ui", "ogc_api_connection_dialog.ui")
)


class ConnectionDialog(BASE, WIDGET):
    """OGC API connection dialog."""

    def __init__(self, parent: QWidget = None, connection: str | None = None) -> None:
        """Initialises the dialog.

        :param parent: Optional parent widget.
        :type parent: QWidget
        :param connection: Optional connection name.
        :type connection: str|None
        """
        super().__init__(parent)
        self.setupUi(self)

        QgsGui.instance().enableAutoGeometryRestore(self)

        self.connection = connection
        if self.connection:
            settings = QgsSettings()
            self.edit_name.setText(self.connection)
            self.edit_url.setText(
                settings.value(f"ogcapiclient/{self.connection}/url", "", str)
            )
            self.auth_widget.setConfigId(
                settings.value(f"ogcapiclient/{self.connection}/auth_cfg", "", str)
            )

    def accept(self) -> None:
        name = self.edit_name.text().strip()
        if name == "":
            QMessageBox.warning(
                self,
                self.tr("Empty name"),
                self.tr("Connection name can not be empty!"),
            )
            return
        url = self.edit_url.text().strip()
        auth_cfg = self.auth_widget.configId()

        settings = QgsSettings()

        if self.connection and self.connection.lower() != name.lower():
            settings.remove(f"ogcapiclient/{self.connection}")

        settings.setValue(f"ogcapiclient/{name}/url", url)
        settings.setValue(f"ogcapiclient/{name}/auth_cfg", auth_cfg)

        QDialog.accept(self)
