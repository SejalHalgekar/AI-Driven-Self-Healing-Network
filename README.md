

\# 📡 AI-Driven Self-Healing Network using SDN and Real-Time Traffic Analytics



<p align="center">

&#x20; <b>An intelligent wireless SDN network for signal monitoring, weak connection detection and simulated self-healing.</b>

</p>



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />

&#x20; <img src="https://img.shields.io/badge/Networking-SDN-green" />

&#x20; <img src="https://img.shields.io/badge/Platform-Mininet--WiFi-orange" />

&#x20; <img src="https://img.shields.io/badge/OS-Ubuntu-purple?logo=ubuntu" />

</p>



\---



\## ✨ Overview



\*\*AI-Driven Self-Healing Network\*\* is an academic project that explores intelligent network monitoring and automated recovery in wireless Software Defined Networking (SDN).



The system uses Mininet-WiFi to create a wireless network topology consisting of wireless stations, primary and backup access points, an SDN switch and a controller.



It monitors Received Signal Strength Indicator (RSSI) values, identifies weak signal conditions and simulates self-healing decisions by suggesting a switch to a backup access point.



\## 🎯 Problem Statement



Wireless networks frequently experience weak signal strength, connectivity issues and network performance degradation.



Traditional networks often require manual monitoring and recovery.



This project explores an intelligent approach to monitoring wireless network conditions and making self-healing decisions to improve network reliability.



\## 🚀 Key Features



\- 📡 Wireless SDN topology implementation using Mininet-WiFi.

\- 📊 RSSI monitoring for wireless stations.

\- 📝 Network monitoring data storage using CSV.

\- 🧠 Threshold-based weak signal detection.

\- 🔄 Simulated backup access-point switching decisions.

\- 📈 Continuous network monitoring at regular intervals.



\## 🏗️ System Architecture



```mermaid

flowchart TD

&#x20;   A\[Wireless Network Topology] --> B\[RSSI Monitoring]

&#x20;   B --> C\[Network Data Logging - CSV]

&#x20;   C --> D\[Decision Engine]

&#x20;   D --> E{Signal Strength}

&#x20;   E -->|Good Signal| F\[Connection Stable]

&#x20;   E -->|Weak Signal| G\[Self-Healing Decision]

&#x20;   G --> H\[Suggest Backup AP - ap2]

```



\## 🌐 Proposed Network Topology



The implemented wireless topology consists of:



| Component | Role |

|---|---|

| c0 | SDN Controller |

| s1 | SDN Switch |

| ap1 | Primary Access Point |

| ap2 | Backup Access Point |

| sta1 | Wireless Station |

| sta2 | Wireless Station |



\### Network Architecture



\- Primary communication through ap1.

\- Backup communication path through ap2.

\- SDN controller manages the network components.

\- RSSI monitoring identifies weak wireless connections.



\## 🧩 Project Modules



\### 1. Wireless Network Topology



\*\*File:\*\* `topology/self\_healing\_topology.py`



\- Creates wireless stations and access points.

\- Configures the SDN switch and controller.

\- Establishes network links.

\- Visualizes the network topology using Mininet-WiFi.



\### 2. RSSI Monitoring Module



\*\*File:\*\* `monitoring/rssi\_monitor.py`



\- Monitors two wireless stations.

\- Generates simulated RSSI readings.

\- Classifies signal conditions as GOOD or WEAK SIGNAL.

\- Stores readings with timestamps in CSV format.

\- Repeats monitoring every 5 seconds.



\### 3. AI Decision Engine



\*\*File:\*\* `ml\_model/decision\_engine.py`



\- Reads network monitoring data.

\- Checks RSSI values against a predefined threshold.

\- Identifies weak signal conditions.

\- Prints a simulated decision to switch the station to the backup AP.



\*\*Note:\*\* The recovered implementation uses threshold-based decision logic. It does not contain a trained machine learning model or execute an actual access-point switch.



\## 🛠️ Technology Stack



| Layer | Technology |

|---|---|

| Programming Language | Python |

| Network Simulation | Mininet-WiFi |

| Networking | Software Defined Networking |

| Wireless Communication | wmediumd |

| Data Processing | Pandas |

| Data Storage | CSV |

| Operating System | Ubuntu Linux |

| Virtualization | Oracle VirtualBox |



\## 📁 Project Structure



```text

AI-Driven-Self-Healing-Network/

│

├── ml\_model/

│   └── decision\_engine.py

│

├── monitoring/

│   ├── network\_log.csv

│   └── rssi\_monitor.py

│

├── topology/

│   ├── self\_healing\_topology.py

│   └── AP configuration files

│

├── README.md

├── requirements.txt

└── .gitignore

```



\## ⚙️ Installation and Setup



\### Prerequisites



\- Ubuntu Linux

\- Python 3

\- Mininet-WiFi

\- Git



\### 1. Clone the Repository



```bash

git clone https://github.com/SejalHalgekar/AI-Driven-Self-Healing-Network.git

```



\### 2. Navigate to the Project



```bash

cd AI-Driven-Self-Healing-Network

```



\### 3. Install Python Dependencies



```bash

pip3 install -r requirements.txt

```



\### 4. Run the Network Topology



```bash

cd topology

sudo python3 self\_healing\_topology.py

```



\### 5. Run RSSI Monitoring



Open another terminal:



```bash

cd monitoring

python3 rssi\_monitor.py

```



\### 6. Run the Decision Engine



Open another terminal:



```bash

cd ml\_model

python3 decision\_engine.py

```



Press `Ctrl + C` to stop the monitoring processes.



\## 📊 Sample Output



```text

Starting AI Self-Healing RSSI Monitoring...



sta1 RSSI: -90 dBm --> WEAK SIGNAL

sta2 RSSI: -50 dBm --> GOOD



\------------------------------------------------



Starting AI Decision Engine...



sta1 Current RSSI: -90 dBm



AI DECISION: Weak signal detected for sta1



SELF-HEALING ACTION: Switching sta1 to Backup AP (ap2)

```



\*The monitoring module uses simulated RSSI values.\*



\## 🔮 Future Scope



\- Integration of real-time wireless RSSI measurements.

\- Implementation of actual automatic AP switching.

\- Integration of trained machine learning models.

\- Development of a real-time network monitoring dashboard.

\- Network performance and congestion analysis.

\- IoT network integration.

\- Cloud-based deployment.



\## 👩‍💻 Project Team



\*\*Academic Institution:\*\* KLE Technological University  

\*\*School:\*\* School of Computer Science and Engineering  

\*\*Project Guide:\*\* Prof. Amey Muchundi



\## 👤 Author



\*\*Sejal Halgekar\*\*



\- GitHub: \[SejalHalgekar](https://github.com/SejalHalgekar)

\- LinkedIn: \[Connect with me](https://www.linkedin.com/in/sejal-halgekar-bbba73356)



\---



<p align="center">

&#x20; ⭐ If you find this project interesting, consider giving it a star!

</p>



