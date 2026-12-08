
# Linux Server Monitor

A Python-based Linux system monitoring application with Ansible automation for deployment and configuration.

This project was developed to build practical experience with Linux administration, Python programming, system monitoring and infrastructure automation.

## Project Overview

Linux Server Monitor collects and displays system performance information, including:

- CPU usage
- Memory usage
- Disk usage
- Hostname and system timestamp

The application supports single monitoring checks and continuous monitoring. Performance information is recorded in a log file.

Ansible automates the deployment process, including package management, application files, Python virtual environment creation, dependency installation and application execution.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| psutil | System performance monitoring |
| Linux / Ubuntu | Development environment |
| Ansible | Deployment automation |
| Git | Version control |
| Python venv | Dependency isolation |

## Project Structure

```text
linux-server-monitor/
├── monitor.py
├── setup.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

### System Monitoring

Collects CPU, memory and disk usage using Python and psutil.

### Continuous Monitoring

Allows the application to monitor system performance every 10 seconds.

### Logging

Records performance information and warnings in `system_monitor.log`.

### Ansible Automation

The Ansible playbook automates:

1. Required Linux package checks and installation.
2. Application directory creation.
3. Python script deployment.
4. Requirements file deployment.
5. Python virtual environment creation.
6. Python dependency installation.
7. Application execution and output display.

## Installation and Usage

### Requirements

- Ubuntu Linux
- Python 3
- Python venv
- Git
- Ansible

### Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd linux-server-monitor
```

### Install dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Run a single monitoring check

```bash
python monitor.py
```

### Run continuous monitoring

```bash
python monitor.py --continuous
```

Press CTRL+C to stop continuous monitoring.

## Ansible Deployment

The project includes an Ansible playbook called `setup.yml`.

Run the following command:

```bash
ansible-playbook -i localhost, -c local setup.yml --ask-become-pass
```

The playbook prepares the Linux environment, deploys the application to `/opt/server-monitor`, installs dependencies and executes a monitoring check.

**Note:** The current playbook uses the Linux username `elijah`. Change the ownership and execution references in `setup.yml` if deploying under a different username.

## Development Environment

Developed and tested using:

- Ubuntu 20.04.5 LTS
- Windows Subsystem for Linux 2 (WSL2)
- Python 3.8
- Ansible Core 2.13.13
- psutil 7.2.2

This project was developed and tested in a WSL2 environment, not on a production server.

## Future Improvements

- Linux service management using systemd.
- Configurable monitoring thresholds.
- Improved error handling and reporting.
- Automated testing.
- Containerisation using Docker or Podman.
- Monitoring multiple Linux systems.

## Author

Elijah Fontugne

Computer Systems Graduate

