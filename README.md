# 🌲 OGC API Client for Navigator

🇵🇹 Português · [🇬🇧 English](README.en.md)

> Plugin QGIS para descobrir, visualizar e descarregar dados geoespaciais a partir de serviços **OGC API** — desenvolvido pela **NaturalGIS** para **The Navigator Company**.

![QGIS](https://img.shields.io/static/v1?label=QGIS&message=3.44%2B&color=589632)
![Version](https://img.shields.io/static/v1?label=version&message=1.0.0&color=blue)
![License](https://img.shields.io/static/v1?label=license&message=GPL-2.0&color=orange)
![Funding](https://img.shields.io/static/v1?label=funded%20by&message=PRR%20%2B%20NextGenerationEU&color=003399)

![Logótipos](ogcapiclient/icons/logos.png)

---

## 📖 Enquadramento

Este plugin foi desenvolvido no âmbito da **Agenda Mobilizadora TransForm**, integrado no projeto **P1.7 — Bases de Dados Geográficas e aplicações para a gestão florestal**.

O projeto é financiado pelo **Plano de Recuperação e Resiliência (PRR)** português e pela **União Europeia** através do fundo **NextGenerationEU**.

|                       |                                                       |
| --------------------- | ----------------------------------------------------- |
| **Conceptualização**  | The Navigator Company                                 |
| **Desenvolvimento**   | NaturalGIS                                            |
| **Programa**          | Agenda Mobilizadora TransForm — projeto P1.7          |
| **Financiamento**     | PRR + União Europeia (NextGenerationEU)               |

## ✨ Funcionalidades

- 🔎 **Descoberta automática** de servidores OGC API: landing page → conformance → collections.
- 🗂️ **Gestão de ligações** a servidores (com ligação por omissão pré-configurada no primeiro arranque).
- 🔐 **Autenticação** através das configurações de autenticação do QGIS.
- 🧭 Suporte a três tipos de coleções:
  - **OGC API – Features** (dados vetoriais);
  - **OGC API – Tiles** raster (mapas em *tiles*);
  - **OGC API – Tiles** vetoriais (*vector tiles*).
- ➕ **Adição direta ao projeto QGIS** das coleções selecionadas.
- 📦 **Descarga offline** de coleções para **MBTiles**, limitada a uma área de interesse, com estimativa de nº de *tiles* e aviso acima de um limiar.
- ⏱️ **Operações em segundo plano** (`QgsTask`), com barra de progresso e cancelamento — a interface nunca bloqueia.
- 🌐 Interface em **português** (i18n) e ajuda em PDF integrada.

## 🚀 Instalação

1. Copiar (ou ligar por *symlink*) a pasta `ogcapiclient/` para o diretório de plugins do perfil QGIS:
   - **Windows:** `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\`
   - **Linux:** `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/`
   - **macOS:** `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/`
2. Reiniciar o QGIS.
3. Ativar em **Plugins ▸ Gerir e instalar plugins ▸ Instalados**.
4. Abrir o painel em **Web ▸ OGC API Client** (ou na barra de ferramentas Web).

**Requisitos:** QGIS ≥ 3.44 (testado até à série 4.x, conforme `metadata.txt`).

## 🗺️ Estrutura do repositório

```text
.
├── LICENSE                      # GNU GPL v2
├── README.md                    # Este ficheiro (português)
├── README.en.md                 # Versão em inglês
└── ogcapiclient/                # Pacote do plugin (pasta a distribuir)
    ├── __init__.py              # Ponto de entrada (classFactory) do QGIS
    ├── plugin.py                # Classe principal: ações, menu Web, dock, tradução
    ├── metadata.txt             # Metadados do plugin QGIS
    │
    ├── core/                    # 🧠 Lógica pura, sem dependência do QGIS
    │   ├── ogc_api_client.py    #    Cliente OGC API (discovery, tilesets, tiles)
    │   ├── interfaces.py        #    Protocolos injetados: Loader, Logger, Feedback
    │   ├── models.py            #    Dataclasses (Link, Collection, DiscoveryResult, …)
    │   ├── enums.py             #    CollectionType, ClientError, LogLevel
    │   ├── constants.py         #    Relações de links OGC, MIME types, TMS
    │   ├── exceptions.py        #    OgcApiClientError, MbTilesError
    │   ├── mbtiles.py           #    Escritor de MBTiles
    │   └── utils.py             #    Parsing de links/coleções/tilesets, cache
    │
    ├── qgis_backend/            # 🔌 Implementações concretas sobre a API do QGIS
    │   ├── loader.py            #    HTTP via QgsBlockingNetworkRequest
    │   ├── logger.py            #    Logging via QgsMessageLog
    │   ├── feedback.py          #    Ponte QgsFeedback ↔ QgsTask
    │   ├── layer_manager.py     #    Criação de camadas e adição ao projeto
    │   ├── download_manager.py  #    Plano de descarga offline
    │   ├── utils.py             #    Utilitários (tiles, extensões, CRS)
    │   └── tasks/               #    Tarefas em segundo plano (QgsTask)
    │       ├── ogc_discovery_task.py
    │       ├── layer_preparation_task.py
    │       └── download_task.py
    │
    ├── gui/                     # 🖥️ Interface (PyQt)
    │   ├── ogc_api_client_dock.py
    │   ├── ogc_api_connection_dialog.py
    │   ├── about_dialog.py
    │   ├── constants.py · enums.py · utils.py
    │
    ├── ui/                      # Ficheiros Qt Designer (.ui)
    ├── icons/                   # Ícone do plugin e logótipos
    ├── i18n/                    # Traduções (ogcapiclient_pt.ts)
    ├── help/                    # Manual de utilizador (PDF)
    └── tests/                   # Testes unitários e de integração
        ├── data/                #    Respostas JSON OGC API de exemplo
        ├── mocked_webserver.py  #    Servidor HTTP simulado
        └── suite.py             #    Executor da suite de testes
```

### 🏗️ Decisões de arquitetura

O código segue uma separação em camadas, que facilita testes e manutenção:

| Camada          | Responsabilidade                                                  | Depende do QGIS? |
| --------------- | ----------------------------------------------------------------- | :--------------: |
| `core`          | Protocolo OGC API, modelos de dados, MBTiles                      |        ❌        |
| `qgis_backend`  | Adaptadores concretos (rede, logs, tarefas, camadas)              |        ✅        |
| `gui`           | Painel, diálogos e interação com o utilizador                     |        ✅        |

O `OgcApiClient` (em `core`) recebe por **injeção de dependências** um `Loader`, um `Logger` e um `Feedback` (definidos como `Protocol` em `core/interfaces.py`). Isto permite testá-lo com *mocks*, sem QGIS, e trocar a implementação de rede sem tocar na lógica.

```text
 GUI (dock) ──▶ Tasks (QgsTask) ──▶ OgcApiClient ──▶ Loader (QgisLoader)
                    │                    │
                    ▼                    ▼
             LayerManager          models / utils
           (camadas no projeto)
```

## 🧪 Testes

Os testes encontram-se em `ogcapiclient/tests/` e usam `unittest`, com um servidor web simulado e respostas JSON de exemplo em `tests/data/`.

Como parte dos testes depende de `qgis.core`, devem ser executados com o Python do QGIS (por exemplo, a partir da **OSGeo4W Shell** ou da consola Python do QGIS):

```bash
cd ogcapiclient
python -m unittest discover -s tests -t .
# ou
python tests/suite.py
```

## 🌍 Traduções

As cadeias da interface estão em `i18n/ogcapiclient_pt.ts`. Para atualizar e compilar:

```bash
pylupdate5 ... -ts i18n/ogcapiclient_pt.ts   # extrair novas cadeias
lrelease i18n/ogcapiclient_pt.ts             # gerar o .qm
```

## 💬 Como contribuir

As contribuições são feitas através dos [**Issues**](https://github.com/TheNavigatorCompany/ogcapiclient/issues) deste repositório:

- 🐞 **Reportar um erro:** descreva o que esperava, o que aconteceu e os passos para reproduzir. Indique a versão do QGIS e do plugin, o sistema operativo e, se possível, as mensagens do painel *Registo de mensagens* (separador *OGC API Client*).
- 💡 **Sugerir uma melhoria:** explique o caso de uso e o resultado pretendido.
- ❓ **Colocar uma dúvida:** abra um issue com a pergunta e o contexto.

Antes de abrir um novo issue, verifique se já existe um semelhante. Não inclua credenciais, tokens ou outros dados sensíveis nos issues, nem capturas de ecrã que os mostrem.

## 📄 Licença

Distribuído sob a licença **GNU General Public License v2** — ver [LICENSE](LICENSE).

## 🤝 Créditos

- **Conceptualização:** [The Navigator Company](https://thenavigatorcompany.com)
- **Desenvolvimento:** [NaturalGIS](https://www.naturalgis.pt/)
- **Financiamento:** Plano de Recuperação e Resiliência (PRR) e União Europeia — NextGenerationEU
