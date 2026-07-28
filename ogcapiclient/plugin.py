"""Main plugin class."""

import os

from qgis.core import QgsApplication, QgsSettings
from qgis.gui import QgisInterface
from qgis.PyQt.QtCore import QCoreApplication, Qt, QTranslator, QUrl
from qgis.PyQt.QtGui import QDesktopServices, QIcon
from qgis.PyQt.QtWidgets import QAction

from ogcapiclient.gui.about_dialog import OgcApiClientAboutDialog
from ogcapiclient.gui.ogc_api_client_dock import OgcApiClientDock

PLUGIN_PATH = os.path.dirname(__file__)


class OgcApiClientPlugin:
    def __init__(self, iface: QgisInterface) -> None:
        """Initialized the plugin."""
        self.iface = iface

        locale = QgsApplication.locale()
        qm_path = f"{PLUGIN_PATH}/i18n/ogcapiclient_{locale}.qm"

        if os.path.exists(qm_path):
            self.translator = QTranslator()
            self.translator.load(qm_path)
            QCoreApplication.installTranslator(self.translator)

    def initGui(self) -> None:
        """Registers plugin within the QGIS UI."""
        self.dock = OgcApiClientDock(self.iface)

        self.action_dock = QAction(self.tr("OGC API Client"), self.iface.mainWindow())
        self.action_dock.setCheckable(True)
        self.action_dock.setIcon(QIcon(os.path.join(PLUGIN_PATH, "icons", "icon.png")))
        self.action_dock.setObjectName("openOgcApiClient")
        self.dock.setToggleVisibilityAction(self.action_dock)

        self.action_about = QAction(self.tr("About"), self.iface.mainWindow())
        self.action_about.setObjectName("openOgcApiClientAbout")
        self.action_about.triggered.connect(self.open_about)

        self.action_help = QAction(self.tr("Help"), self.iface.mainWindow())
        self.action_help.setObjectName("openOgcApiClientHelp")
        self.action_help.triggered.connect(self.open_help)

        self.iface.addPluginToWebMenu(self.tr("OGC API Client"), self.action_dock)
        self.iface.addPluginToWebMenu(self.tr("OGC API Client"), self.action_help)
        self.iface.addPluginToWebMenu(self.tr("OGC API Client"), self.action_about)
        self.iface.addWebToolBarIcon(self.action_dock)

        self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)
        self.dock.hide()

        settings = QgsSettings()
        if settings.value("ogcapiclient/first_run", True, bool):
            settings.setValue(
                "ogcapiclient/DGT/url", "https://ogcapi.dgterritorio.gov.pt"
            )
            settings.setValue("ogcapiclient/first_run", False)

    def unload(self) -> None:
        """Unregisters plugin from the QGIS UI."""
        if self.dock:
            self.dock.deleteLater()
            self.dock = None
        self.iface.removePluginWebMenu(self.tr("OGC API Client"), self.action_dock)
        self.iface.removePluginWebMenu(self.tr("OGC API Client"), self.action_help)
        self.iface.removePluginWebMenu(self.tr("OGC API Client"), self.action_about)
        self.iface.removeWebToolBarIcon(self.action_dock)

    def open_about(self) -> None:
        """Opens plugin about dialog."""
        dialog = OgcApiClientAboutDialog()
        dialog.exec()

    def open_help(self) -> None:
        """Opens plugin documentation."""
        QDesktopServices.openUrl(
            QUrl.fromLocalFile(os.path.join(PLUGIN_PATH, "help", "ogcapiclient.pdf"))
        )

    def tr(self, text: str) -> str:
        """Returns translated version of the input string.

        :param text: String to translate.
        :type text: str
        :returns: Translated version of the string.
        :rtype: str
        """
        return QCoreApplication.translate(self.__class__.__name__, text)
