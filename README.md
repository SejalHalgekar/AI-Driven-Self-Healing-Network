 <h1 align="center">📡 AI-Driven Self-Healing Network</h1>

<p align="center">
  <img src="assets/network-hero.png" width="480" alt="Global Network Connectivity"/>
</p>

<p align="center">
  <strong>Intelligent Wireless Networking | Software Defined Networking | Real-Time Traffic Analytics</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Mininet--WiFi-Network%20Simulation-orange"/>
  <img src="https://img.shields.io/badge/SDN-Networking-00A6D6"/>
  <img src="https://img.shields.io/badge/Linux-Ubuntu-E95420?logo=ubuntu&logoColor=white"/>
  <img src="https://img.shields.io/badge/Status-Academic%20Project-blue"/>
</p>

---

<h2>✨ Overview</h2>

AI-Driven Self-Healing Network is an academic project exploring intelligent monitoring and recovery in wireless Software Defined Networking (SDN).

The system implements a wireless network topology using Mininet-WiFi, monitors simulated Received Signal Strength Indicator (RSSI) values, identifies weak signal conditions and generates self-healing decisions suggesting a switch to a backup access point.

<h2>🌐 AI-Powered Digital Network</h2>

<p align="center">
  <img src="assets/network-flow.png" width="420" alt="AI-Powered Digital Network"/>
</p>

<h2>🎯 Problem Statement</h2>

Wireless networks can experience weak signal strength, connectivity issues and network performance degradation.

Traditional networks often require manual monitoring and recovery. This project explores an intelligent approach to monitoring wireless network conditions and generating self-healing decisions.

<h2>🚀 Key Features</h2>

- 📡 Wireless SDN topology using Mininet-WiFi.
- 📊 RSSI monitoring for wireless stations.
- 📝 Network monitoring data storage using CSV.
- 🧠 Threshold-based weak signal detection.
- 🔄 Simulated backup access-point switching decisions.
- ⏱️ Continuous monitoring at regular intervals.

<h2>🏗️ System Architecture</h2>

```mermaid
flowchart TD
    A["Wireless Network Topology"] --> B["RSSI Monitoring"]
    B --> C["Network Data Logging - CSV"]
    C --> D["Decision Engine"]
    D --> E{"Signal Strength"}
    E -->|"Good Signal"| F["Connection Stable"]
    E -->|"Weak Signal"| G["Self-Healing Decision"]
    G --> H["Suggest Backup AP - ap2"]
```

<h2>🌐 Wireless SDN Topology</h2>

The implemented topology consists of a centralized SDN controller, an SDN switch, two wireless access points and two wireless stations.

| Component | Role |
|---|---|
| c0 | SDN Controller |
| s1 | SDN Switch |
| ap1 | Primary Access Point |
| ap2 | Backup Access Point |
| sta1 | Wireless Station |
| sta2 | Wireless Station |

**Network communication concept**

- ap1 represents the primary access point.
- ap2 represents the backup access point.
- The SDN controller manages the network components.
- RSSI monitoring identifies weak wireless signal conditions.

<h2>🧩 Project Modules</h2>

<h3>1. Wireless Network Topology</h3>

**File:** `topology/self_healing_topology.py`

- Creates wireless stations and access points.
- Configures the SDN switch and controller.
- Establishes network links.
- Visualizes the topology using Mininet-WiFi.

<h3>2. RSSI Monitoring Module</h3>

**File:** `monitoring/rssi_monitor.py`

- Monitors two wireless stations.
- Generates simulated RSSI readings.
- Classifies signal conditions as GOOD or WEAK SIGNAL.
- Stores timestamped readings in CSV format.
- Repeats monitoring every five seconds.

<h3>3. Decision Engine</h3>

**File:** `ml_model/decision_engine.py`

- Reads network monitoring records.
- Checks RSSI values against a predefined threshold.
- Identifies weak signal conditions.
- Generates a simulated decision to switch a station to the backup AP.

**Implementation note:** The recovered decision engine uses threshold-based logic rather than a trained machine learning model. The backup switching action is printed as a simulation; actual access-point switching is not implemented.

<h2>🛠️ Technology Stack</h2>

| Layer | Technology |
|---|---|
| Programming | Python |
| Network Simulation | Mininet-WiFi |
| Networking | Software Defined Networking |
| Wireless Medium | wmediumd |
| Data Processing | Pandas |
| Data Storage | CSV |
| Operating System | Ubuntu Linux |
| Virtualization | Oracle VirtualBox |

<h2>📁 Project Structure</h2>

```text
AI-Driven-Self-Healing-Network/
│
├── assets/
│   ├── network-hero.png
│   └── network-flow.png
│
├── ml_model/
│   └── decision_engine.py
│
├── monitoring/
│   ├── network_log.csv
│   └── rssi_monitor.py
│
├── topology/
│   ├── self_healing_topology.py
│   └── AP configuration files
│
├── README.md
├── requirements.txt
└── .gitignore
```

<h2>⚙️ Installation and Setup</h2>

<h3>Prerequisites</h3>

- Ubuntu Linux
- Python 3
- Mininet-WiFi
- Git

<h3>1. Clone the Repository</h3>

```bash
git clone https://github.com/SejalHalgekar/AI-Driven-Self-Healing-Network.git
```

<h3>2. Navigate to the Project</h3>

```bash
cd AI-Driven-Self-Healing-Network
```

<h3>3. Install Python Dependencies</h3>

```bash
pip3 install -r requirements.txt
```

Mininet-WiFi and its system dependencies must be installed separately.

<h3>4. Run the Network Topology</h3>

```bash
sudo python3 topology/self_healing_topology.py
```

<h3>5. Run RSSI Monitoring</h3>

Open another terminal from the project root:

```bash
cd monitoring
python3 rssi_monitor.py
```

<h3>6. Run the Decision Engine</h3>

Open another terminal from the project root:

```bash
cd ml_model
python3 decision_engine.py
```

Press `Ctrl + C` to stop the monitoring processes.

<h2>📊 Sample Output</h2>

```text
Starting AI Self-Healing RSSI Monitoring...

sta1 RSSI: -90 dBm --> WEAK SIGNAL
sta2 RSSI: -50 dBm --> GOOD

Starting AI Decision Engine...

sta1 Current RSSI: -90 dBm

AI DECISION: Weak signal detected for sta1

SELF-HEALING ACTION: Switching sta1 to Backup AP (ap2)
```

*Illustrative output based on the recovered monitoring and decision-engine logic.*

<h2>🔮 Future Scope</h2>

- Real-time wireless RSSI collection.
- Actual automatic access-point switching.
- Integration of trained machine learning models.
- Real-time network monitoring dashboard.
- Network congestion and performance prediction.
- IoT network integration.
- Cloud-based deployment.

<h2>🤝 Project Author</h2>

**Sejal Halgekar**

- GitHub: [SejalHalgekar](https://github.com/SejalHalgekar)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/sejal-halgekar-bbba73356)

---

<p align="center">
  <strong>Exploring Intelligent Networking and Automated Network Recovery.</strong>
  <br/>
  ⭐ Thank you for visiting this project!
</p>
