# 📡 AI-Driven Self-Healing Network

<p align="center">
  <img src="assets/network-hero.png" width="100%" alt="AI-Driven Self-Healing Network"/>
</p>

<p align="center">
  <b>Intelligent Wireless Networking | Software Defined Networking | Real-Time Traffic Analytics</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Mininet--WiFi-Network%20Simulation-orange"/>
  <img src="https://img.shields.io/badge/SDN-Networking-00A6D6"/>
  <img src="https://img.shields.io/badge/Linux-Ubuntu-E95420?logo=ubuntu&logoColor=white"/>
  <img src="https://img.shields.io/badge/Status-Academic%20Project-blue"/>
</p>

---

## ✨ Overview

AI-Driven Self-Healing Network is an academic project exploring intelligent monitoring and recovery in wireless Software Defined Networking (SDN).

The system implements a wireless network topology using Mininet-WiFi, monitors simulated Received Signal Strength Indicator (RSSI) values, identifies weak signal conditions and generates self-healing decisions suggesting a switch to a backup access point.

## 🎬 Network Operation Visualization

<p align="center">
  <img src="assets/network-flow.gif" width="100%" alt="Network monitoring and simulated self-healing animation"/>
</p>

<p align="center">
  <i>Illustrative visualization of network monitoring, weak-signal detection and simulated backup-path recovery.</i>
</p>

## 🎯 Problem Statement

Wireless networks can experience weak signal strength, connectivity issues and network performance degradation.

Traditional networks often require manual monitoring and recovery. This project explores an intelligent approach to monitoring wireless network conditions and generating self-healing decisions.

## 🚀 Key Features

- 📡 Wireless SDN topology using Mininet-WiFi.
- 📊 RSSI monitoring for wireless stations.
- 📝 Network monitoring data storage using CSV.
- 🧠 Threshold-based weak signal detection.
- 🔄 Simulated backup access-point switching decisions.
- ⏱️ Continuous monitoring at regular intervals.

## 🏗️ System Architecture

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

## 🌐 Wireless SDN Topology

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

## 🧩 Project Modules

**1. Wireless Network Topology**

File: `topology/self_healing_topology.py`

- Creates wireless stations and access points.
- Configures the SDN switch and controller.
- Establishes network links.
- Visualizes the topology using Mininet-WiFi.

**2. RSSI Monitoring Module**

File: `monitoring/rssi_monitor.py`

- Monitors two wireless stations.
- Generates simulated RSSI readings.
- Classifies signal conditions as GOOD or WEAK SIGNAL.
- Stores timestamped readings in CSV format.
- Repeats monitoring every five seconds.

**3. Decision Engine**

File: `ml_model/decision_engine.py`

- Reads network monitoring records.
- Checks RSSI values against a predefined threshold.
- Identifies weak signal conditions.
- Generates a simulated decision to switch a station to the backup AP.

**Implementation note:** The recovered decision engine uses threshold-based logic rather than a trained machine learning model. The backup switching action is printed as a simulation; actual access-point switching is not implemented.

## 🛠️ Technology Stack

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

## 📁 Project Structure

```text
AI-Driven-Self-Healing-Network/
│
├── assets/
│   ├── network-hero.png
│   └── network-flow.gif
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

## ⚙️ Installation and Setup

**Prerequisites**

- Ubuntu Linux
- Python 3
- Mininet-WiFi
- Git

**1. Clone the repository**

```bash
git clone https://github.com/SejalHalgekar/AI-Driven-Self-Healing-Network.git
```

**2. Navigate to the project**

```bash
cd AI-Driven-Self-Healing-Network
```

**3. Install Python dependencies**

```bash
pip3 install -r requirements.txt
```

Mininet-WiFi and its system dependencies must be installed separately.

**4. Run the network topology**

```bash
sudo python3 topology/self_healing_topology.py
```

**5. Run RSSI monitoring**

Open another terminal from the project root:

```bash
cd monitoring
python3 rssi_monitor.py
```

**6. Run the decision engine**

Open another terminal from the project root:

```bash
cd ml_model
python3 decision_engine.py
```

Press `Ctrl + C` to stop the monitoring processes.

## 📊 Sample Output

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

## 🔮 Future Scope

- Real-time wireless RSSI collection.
- Actual automatic access-point switching.
- Integration of trained machine learning models.
- Real-time network monitoring dashboard.
- Network congestion and performance prediction.
- IoT network integration.
- Cloud-based deployment.

## 👩‍💻 Project Information

**Institution:** KLE Technological University

**School:** School of Computer Science and Engineering

**Project Guide:** Prof. Amey Muchundi

## 🤝 Project Author

**Sejal Halgekar**

- GitHub: [SejalHalgekar](https://github.com/SejalHalgekar)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/sejal-halgekar-bbba73356)

---

<p align="center">
  <b>Exploring Intelligent Networking and Automated Network Recovery.</b>
  <br/>
  ⭐ Thank you for visiting this project!
</p>