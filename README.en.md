# 🌲 OGC API Client for Navigator

[🇵🇹 Português](README.md) · 🇬🇧 English

> QGIS plugin to discover, visualise and download geospatial data from **OGC API** services — developed by **NaturalGIS** for **The Navigator Company**.

![QGIS](https://img.shields.io/static/v1?label=QGIS&message=3.44%2B&color=589632)
![Version](https://img.shields.io/static/v1?label=version&message=1.0.0&color=blue)
![License](https://img.shields.io/static/v1?label=license&message=GPL-2.0&color=orange)
![Funding](https://img.shields.io/static/v1?label=funded%20by&message=PRR%20%2B%20NextGenerationEU&color=003399)

![Logos](ogcapiclient/icons/logos.png)

---

## 📖 Background

This plugin was developed under the **Mobilizing Agenda TransForm**, as part of project **P1.7 — Advances in Geographical Databases for forestry**.

The project is funded by the Portuguese **Recovery and Resilience Plan (PRR)** and by the **European Union** through the **NextGenerationEU** fund.

|                       |                                                       |
| --------------------- | ----------------------------------------------------- |
| **Conceptualisation** | The Navigator Company                                 |
| **Development**       | NaturalGIS                                            |
| **Programme**         | Mobilizing Agenda TransForm — project P1.7            |
| **Funding**           | PRR + European Union (NextGenerationEU)               |

## ✨ Features

- 🔎 **Automatic discovery** of OGC API servers: landing page → conformance → collections.
- 🗂️ **Connection management** (with a pre-configured default connection on first run).
- 🔐 **Authentication** through the QGIS authentication configurations.
- 🧭 Support for three collection types:
  - **OGC API – Features** (vector data);
  - **OGC API – Tiles**, raster (map tiles);
  - **OGC API – Tiles**, vector (*vector tiles*).
- ➕ **Add selected collections directly** to the QGIS project.
- 📦 **Offline download** of collections to **MBTiles**, restricted to an area of interest, with a tile-count estimate and a warning above a threshold.
- ⏱️ **Background operations** (`QgsTask`) with progress bar and cancellation — the UI never blocks.
- 🌐 **Portuguese** user interface (i18n) and built-in PDF help.

## 🚀 Installation

1. Copy (or symlink) the `ogcapiclient/` folder into the plugins directory of your QGIS profile:
   - **Windows:** `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\`
   - **Linux:** `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/`
   - **macOS:** `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/`
2. Restart QGIS.
3. Enable it under **Plugins ▸ Manage and Install Plugins ▸ Installed**.
4. Open the panel from **Web ▸ OGC API Client** (or the Web toolbar).

**Requirements:** QGIS ≥ 3.44 (up to the 4.x series, as per `metadata.txt`).

## 🗺️ Repository structure

```text
.
├── LICENSE                      # GNU GPL v2
├── README.md                    # Portuguese version
├── README.en.md                 # This file (English)
└── ogcapiclient/                # Plugin package (the folder to distribute)
    ├── __init__.py              # QGIS entry point (classFactory)
    ├── plugin.py                # Main class: actions, Web menu, dock, translation
    ├── metadata.txt             # QGIS plugin metadata
    │
    ├── core/                    # 🧠 Pure logic, no QGIS dependency
    │   ├── ogc_api_client.py    #    OGC API client (discovery, tilesets, tiles)
    │   ├── interfaces.py        #    Injected protocols: Loader, Logger, Feedback
    │   ├── models.py            #    Dataclasses (Link, Collection, DiscoveryResult, …)
    │   ├── enums.py             #    CollectionType, ClientError, LogLevel
    │   ├── constants.py         #    OGC link relations, MIME types, TMS
    │   ├── exceptions.py        #    OgcApiClientError, MbTilesError
    │   ├── mbtiles.py           #    MBTiles writer
    │   └── utils.py             #    Link/collection/tileset parsing, cache
    │
    ├── qgis_backend/            # 🔌 Concrete implementations on top of the QGIS API
    │   ├── loader.py            #    HTTP via QgsBlockingNetworkRequest
    │   ├── logger.py            #    Logging via QgsMessageLog
    │   ├── feedback.py          #    QgsFeedback ↔ QgsTask bridge
    │   ├── layer_manager.py     #    Layer creation and adding to the project
    │   ├── download_manager.py  #    Offline download plan
    │   ├── utils.py             #    Utilities (tiles, extents, CRS)
    │   └── tasks/               #    Background tasks (QgsTask)
    │       ├── ogc_discovery_task.py
    │       ├── layer_preparation_task.py
    │       └── download_task.py
    │
    ├── gui/                     # 🖥️ User interface (PyQt)
    │   ├── ogc_api_client_dock.py
    │   ├── ogc_api_connection_dialog.py
    │   ├── about_dialog.py
    │   ├── constants.py · enums.py · utils.py
    │
    ├── ui/                      # Qt Designer files (.ui)
    ├── icons/                   # Plugin icon and logos
    ├── i18n/                    # Translations (ogcapiclient_pt.ts)
    ├── help/                    # User manual (PDF)
    └── tests/                   # Unit and integration tests
        ├── data/                #    Sample OGC API JSON responses
        ├── mocked_webserver.py  #    Mocked HTTP server
        └── suite.py             #    Test suite runner
```

### 🏗️ Architecture

The code is split into layers, which makes it easier to test and maintain:

| Layer           | Responsibility                                                    | Depends on QGIS? |
| --------------- | ----------------------------------------------------------------- | :--------------: |
| `core`          | OGC API protocol, data models, MBTiles                            |        ❌        |
| `qgis_backend`  | Concrete adapters (network, logging, tasks, layers)               |        ✅        |
| `gui`           | Panel, dialogs and user interaction                               |        ✅        |

`OgcApiClient` (in `core`) receives a `Loader`, a `Logger` and a `Feedback` through **dependency injection** (defined as `Protocol`s in `core/interfaces.py`). This allows it to be tested with mocks, without QGIS, and the network implementation to be swapped without touching the logic.

```text
 GUI (dock) ──▶ Tasks (QgsTask) ──▶ OgcApiClient ──▶ Loader (QgisLoader)
                    │                    │
                    ▼                    ▼
             LayerManager          models / utils
          (layers in the project)
```

## 🧪 Tests

Tests live in `ogcapiclient/tests/` and use `unittest`, with a mocked web server and sample JSON responses in `tests/data/`.

Since part of the tests depends on `qgis.core`, they must be run with QGIS's Python (for example from the **OSGeo4W Shell** or the QGIS Python console):

```bash
cd ogcapiclient
python -m unittest discover -s tests -t .
# or
python tests/suite.py
```

## 🌍 Translations

UI strings are in `i18n/ogcapiclient_pt.ts`. To update and compile:

```bash
pylupdate5 ... -ts i18n/ogcapiclient_pt.ts   # extract new strings
lrelease i18n/ogcapiclient_pt.ts             # generate the .qm
```

## 💬 How to contribute

Contributions are made through this repository's [**Issues**](https://github.com/TheNavigatorCompany/ogcapiclient/issues):

- 🐞 **Report a bug:** describe what you expected, what happened and the steps to reproduce it. Include the QGIS and plugin versions, your operating system and, if possible, the messages from the *Log Messages* panel (*OGC API Client* tab).
- 💡 **Suggest an improvement:** explain the use case and the desired outcome.
- ❓ **Ask a question:** open an issue with your question and its context.

Before opening a new issue, please check whether a similar one already exists. Do not include credentials, tokens or other sensitive data in issues, nor screenshots that show them.

## 📄 License

Distributed under the **GNU General Public License v2** — see [LICENSE](LICENSE).

## 🤝 Credits

- **Conceptualisation:** [The Navigator Company](https://thenavigatorcompany.com)
- **Development:** [NaturalGIS](https://www.naturalgis.pt/)
- **Funding:** Recovery and Resilience Plan (PRR) and European Union — NextGenerationEU
