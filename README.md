<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:831843,50:db2777,100:7c3aed&height=210&section=header&text=Demo-Pi&fontSize=46&fontColor=ffffff&fontAlignY=38&desc=IoT%20Edge%20and%20Webcam%20Dataset%20Collection%20Viewer&descAlignY=62&descSize=17&animation=fadeIn" width="100%" alt="Demo-Pi Banner" />
  <p>
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=16&duration=3000&pause=1000&color=F472B6&center=true&vCenter=true&width=760&height=34&lines=LAN-Ready+Raspberry+Pi+and+Edge+Camera+Ingestion+Server;Live+Browser+Webcam+Capture+via+HTML5+MediaDevices+API;Dark+Glassmorphic+Tailwind+Dataset+Curation+Gallery" alt="Animated Highlights" />
  </p>


<br />

<!-- Tech Stack Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/OpenCV-4.9-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/Raspberry%20Pi-Edge%20Ready-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white" alt="Raspberry Pi" />
  <img src="https://img.shields.io/badge/SQLite-Metadata%20DB-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Tailwind%20CSS-Glassmorphism-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind CSS" />
</p>

<!-- GitHub Dynamic Badges -->
<p>
  <a href="https://github.com/j-pushkaraj/Demo-Pi/stargazers"><img src="https://img.shields.io/github/stars/j-pushkaraj/Demo-Pi?style=for-the-badge&color=db2777&logo=github" alt="GitHub Stars" /></a>
  <a href="https://github.com/j-pushkaraj/Demo-Pi/network/members"><img src="https://img.shields.io/github/forks/j-pushkaraj/Demo-Pi?style=for-the-badge&color=9333ea&logo=git" alt="GitHub Forks" /></a>
  <img src="https://img.shields.io/github/repo-size/j-pushkaraj/Demo-Pi?style=for-the-badge&color=7c3aed&logo=files&logoColor=white" alt="Repo Size" />
  <img src="https://img.shields.io/github/last-commit/j-pushkaraj/Demo-Pi?style=for-the-badge&color=831843&logo=clockify&logoColor=white" alt="Last Commit" />
</p>

<!-- Quick Navigation -->
<p>
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#api-endpoints">API Endpoints</a> •
  <a href="#project-structure">Structure</a>
</p>

</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="overview"></a>
## 📸 Executive Overview

**Demo-Pi (Dataset Collection Viewer)** is a lightweight, LAN-ready IoT image acquisition platform built for collecting and curating computer vision datasets from **Raspberry Pi edge cameras** and **live webcams**. It combines a **Flask REST backend**, **SQLite metadata catalog**, an **OpenCV edge capture CLI** (`client/capture.py`), and a dark **glassmorphism Tailwind CSS gallery** with live browser webcam capture and single/bulk dataset management.

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="features"></a>
## ✨ Key Features

| Module | Capability | Implementation Highlights |
| :--- | :--- | :--- |
| 🍓 **Edge Capture Client** | Remote Raspberry Pi / USB capture | `client/capture.py` grabs frames via OpenCV (`cv2.VideoCapture`), warms up the sensor, JPEG-encodes, and uploads via multipart HTTP `POST`. |
| 🎥 **Live Browser Webcam** | Zero-CLI instant capture | Uses `navigator.mediaDevices.getUserMedia` + HTML5 `<canvas>` to snap frames and POST base64 JPEGs directly to `/upload_base64`. |
| 🗂️ **Automated File & DB Sync** | Timestamped dataset storage | Generates unique timestamped filenames (`YYYYMMDD_HHMMSS`), saves images to `static/uploads/`, and indexes metadata in `dataset.db`. |
| 🌌 **Glassmorphism Gallery UI** | Responsive visual curation | Dark mesh-gradient Tailwind CSS grid (1–4 columns) with frosted glass cards, formatted capture timestamps, and hover-reveal actions. |
| 🗑️ **Single & Bulk Cleanup** | Synchronized deletion | REST `DELETE` endpoints remove both SQLite rows and physical image files from disk with confirmation prompts. |
| 🌐 **LAN-Ready Ingestion** | Multi-device edge collection | Flask binds on `0.0.0.0:5001`, allowing multiple Raspberry Pi nodes on the local network to push images to one central viewer. |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="architecture"></a>
## 🏗️ Edge-to-Web Capture Architecture

```mermaid
flowchart LR
    subgraph Sources["Capture Sources"]
        Pi["Raspberry Pi / Edge Node (client/capture.py + OpenCV)"]
        Cam["Browser Webcam (getUserMedia + HTML5 Canvas)"]
    end

    Pi -->|POST /upload multipart/form-data| Server["Flask Server (app.py on 0.0.0.0:5001)"]
    Cam -->|POST /upload_base64 JSON| Server

    subgraph Storage["Persistence Layer"]
        Disk[("Filesystem - static/uploads/*.jpg")]
        DB[("SQLite Catalog - dataset.db / database.py")]
    end

    Server -->|Write Timestamped Image| Disk
    Server -->|Insert / Query / Delete| DB
    Server -->|GET & DELETE /api/images| UI["Glassmorphism Gallery UI (templates/index.html)"]
    Disk -.->|Static Image URLs| UI

    style Pi fill:#831843,stroke:#f472b6,stroke-width:2px,color:#ffffff
    style Cam fill:#9d174d,stroke:#f472b6,stroke-width:2px,color:#ffffff
    style Server fill:#db2777,stroke:#fbcfe8,stroke-width:2px,color:#ffffff
    style Disk fill:#1e293b,stroke:#c084fc,stroke-width:2px,color:#f8fafc
    style DB fill:#1e293b,stroke:#c084fc,stroke-width:2px,color:#f8fafc
    style UI fill:#7c3aed,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="tech-stack"></a>
## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Web Server & API** | ![Flask](https://img.shields.io/badge/Flask_3.0.3-000000?style=flat-square&logo=flask&logoColor=white) | Multipart/base64 image ingestion, gallery rendering, and JSON REST endpoints |
| **Edge Capture** | ![OpenCV](https://img.shields.io/badge/OpenCV_4.9_&_Requests-5C3EE8?style=flat-square&logo=opencv&logoColor=white) | Camera frame acquisition, JPEG encoding, and HTTP upload from edge devices |
| **Metadata Store** | ![SQLite](https://img.shields.io/badge/SQLite3-003B57?style=flat-square&logo=sqlite&logoColor=white) | Lightweight `dataset.db` persistence for image IDs, filenames, and timestamps |
| **Frontend UI** | ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS_&_Vanilla_JS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white) | Responsive glassmorphism gallery, live webcam stream, and Fetch API controls |
| **TLS / Crypto Deps** | ![OpenSSL](https://img.shields.io/badge/pyOpenSSL_&_cryptography-7C3AED?style=flat-square&logo=letsencrypt&logoColor=white) | Included in `requirements.txt` for optional HTTPS/adhoc TLS setups (useful for remote webcam permissions) |

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="getting-started"></a>
## 🚀 Getting Started

### 1. Clone & Set Up Virtual Environment
```bash
git clone https://github.com/j-pushkaraj/Demo-Pi.git
cd Demo-Pi

python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start the Flask Server
```bash
python app.py
```

On startup, `app.py` automatically creates `static/uploads/` and initializes `dataset.db`. Open the gallery at:
- **Local URL:** [`http://127.0.0.1:5001/`](http://127.0.0.1:5001/)
- **LAN URL:** `http://<YOUR_HOST_IP>:5001/`

### 3. Capture Images from Edge Device or Local Camera
```bash
python client/capture.py
```

> [!TIP]
> **Running on a Raspberry Pi or separate machine?**
> Edit `SERVER_URL` (and optionally `CAMERA_INDEX`) at the top of [`client/capture.py`](client/capture.py):
> ```python
> SERVER_URL = "http://192.168.1.X:5001/upload"
> CAMERA_INDEX = 0
> ```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="api-endpoints"></a>
## 📡 REST API Endpoints

| Method | Endpoint | Payload / Params | Status | Description |
| :---: | :--- | :--- | :---: | :--- |
| `GET` | `/` | — | `200` | Renders the live webcam & dataset gallery UI (`index.html`) |
| `POST` | `/upload` | `multipart/form-data` (`image` file) | `201` | Saves uploaded edge image to `static/uploads/` and logs metadata |
| `POST` | `/upload_base64` | JSON `{ "image": "data:image/jpeg;base64,..." }` | `201` | Decodes browser canvas capture, writes JPEG, and logs metadata |
| `GET` | `/api/images` | — | `200` | Returns all images ordered newest-first (`id`, `filename`, `timestamp`, `url`) |
| `DELETE` | `/api/images/<int:image_id>` | Path param `image_id` | `200` / `404` | Deletes a single image record from SQLite and removes the file from disk |
| `DELETE` | `/api/images` | — | `200` | Purges all dataset images from both SQLite and `static/uploads/` |

<details>
<summary><b>🗄️ SQLite Table Schema (<code>database.py</code>)</b></summary>

```sql
CREATE TABLE IF NOT EXISTS images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    timestamp DATETIME
);
```

</details>

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<a id="project-structure"></a>
## 📁 Project Structure

```text
Demo-Pi/
├── app.py                  # Flask server (0.0.0.0:5001), upload handlers & REST API
├── database.py             # SQLite initialization, metadata CRUD & timestamp formatting
├── requirements.txt        # Flask, OpenCV, Requests, pyOpenSSL, cryptography
├── client/
│   └── capture.py          # Edge/Raspberry Pi OpenCV capture & multipart uploader
├── templates/
│   └── index.html          # Tailwind CSS glassmorphism gallery + live webcam UI
└── static/
    └── uploads/            # Auto-created storage directory for captured JPEGs
```

<div align="center">
  <img src="https://raw.githubusercontent.com/j-pushkaraj/j-pushkaraj/main/assets/divider.svg?v=3" width="100%" alt="" />
</div>

<div align="center">

### 👨‍💻 Author

Built with ❤️ by **[Pushkaraj Joshi](https://github.com/j-pushkaraj)**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:831843,50:db2777,100:7c3aed&height=110&section=footer" width="100%" alt="Demo-Pi Footer" />

</div>
