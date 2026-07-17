# DS-GhostMode 🛡️

DS-GhostMode is a professional-grade, cross-platform VPN & IP Rotation tool designed for ethical hacking, Vulnerability Assessment, and Penetration Testing (VAPT). It provides a seamless GUI-based interface to rotate your IP address at custom intervals, ensuring anonymity during security research.

## Key Features
* **Cross-Platform:** Native execution support for Windows (Registry Injection) and Linux (Network Manager Interface).
* **Automated IP Rotation:** Configure your desired rotation interval (in seconds).
* **Kill Switch:** Automated flushing of network proxy settings upon application termination, preventing leakages.
* **Modern GUI:** Built with `CustomTkinter` for a sleek, responsive dark-mode interface.
* **Threaded Engine:** Non-blocking background architecture ensures the GUI stays responsive during IP swaps.

## 📦 Installation & Usage

### 1. Download
Download the latest executable for your OS from the [Releases](https://github.com/dikshantsharma8396/DS-GhostMode/releases) section.

### 2. Running on Windows
1. Extract the `DS-GhostMode-Windows-v1.0.zip` file.
2. Run `DS-GhostMode.exe`.
3. The tool will automatically detect network settings and initialize the proxy rotation engine.

### 3. Running on Kali Linux
1. Extract the `DS-GhostMode-Linux-v1.0.zip` file.
2. Open your terminal in the extracted folder.
3. Make the binary executable:
   ```bash
   chmod +x DS-GhostMode
   ```
4. Run the application:

```bash
./DS-GhostMode
```
## 🛠️ Built With

* Python 3.13 - The core programming language.

* CustomTkinter - For the modern GUI components.

* PyInstaller - For cross-platform executable bundling.

## 🛡️ License
Distributed under the MIT License. See LICENSE for more information.

### ⚠️ Disclaimer
This tool is strictly for educational and ethical penetration testing purposes. The user is responsible for adhering to local laws and ethical guidelines while using this software. Unauthorized access to networks is illegal.   