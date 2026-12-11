# Linux Server Monitor

A Python-based Linux system monitoring application with Ansible automation for deployment and configuration.

This project was developed to build practical experience with Linux administration, Python scripting, system monitoring, automation and configuration management.

## Project Overview

Linux Server Monitor collects and displays essential system performance information, including:

- CPU usage
- Memory usage
- Disk usage
- Hostname
- System date and time

The application supports both individual monitoring checks and continuous monitoring at configurable intervals.

Performance information is also recorded in a log file, providing a history of system resource usage.

Ansible is used to automate application deployment and configuration.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| psutil | System resource monitoring |
| Linux / Ubuntu | Operating system and development environment |
| Ansible | Deployment and configuration automation |
| Git | Version control |
| GitHub | Source code hosting |
| Python venv | Dependency isolation |

## Project Structure

```text
linux-server-monitor/
│
├── monitor.py
├── system_monitor.log
├── requirements.txt
├── README.md
│
├── ansible/
│   ├── inventory.ini
│   └── deploy.yml
│
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/elijelly/linux-server-monitor.git
cd linux-server-monitor
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the monitoring application

```bash
python monitor.py
```

The application displays system performance information and supports continuous monitoring.

Press `CTRL + C` to stop continuous monitoring.

## Ansible Automation

Ansible is used to automate deployment and configuration tasks.

The automation component is designed to:

- Manage application deployment.
- Install required packages.
- Configure the monitoring environment.
- Reduce repetitive manual setup.

## Logging

The application records performance information in `system_monitor.log`.

Each monitoring entry includes:

- Timestamp
- CPU utilisation
- Memory utilisation
- Disk utilisation

## Learning Objectives

This project provides practical experience in:

- Linux command-line administration.
- Python scripting and system monitoring.
- Linux resource management.
- Python dependency management.
- Ansible automation.
- Git and GitHub version control.
- Application deployment and configuration.

## Future Improvements

Potential improvements include:

- Remote server monitoring.
- Automated alerts when resource thresholds are exceeded.
- Historical performance reporting.
- Scheduled monitoring.
- Expanded Ansible deployment capabilities.

## Author

**Elijah Fontugne**

GitHub: [@elijelly](https://github.com/elijelly)
