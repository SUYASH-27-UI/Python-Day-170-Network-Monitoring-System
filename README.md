# Python-Day-170-Network-Monitoring-System
# Python Day 170 – Network Device Monitoring System

## Project Description
A Python application that checks the availability of network devices using ping commands and stores monitoring results in a CSV report.

## Features
- Monitor multiple IP addresses
- Check online/offline status
- Support Windows and Linux ping commands
- Record monitoring timestamps
- Export results to CSV
- Handle command execution errors

## Technologies Used
- Python
- Subprocess
- CSV
- Platform
- Datetime

## Files
- `network_monitor.py` – Main program
- `network_report.csv` – Generated monitoring report

## How to Run
`python network_monitor.py`

## Concepts Learned
Subprocess execution, networking basics, CSV handling, exception handling and operating system detection.

## Note
Ping responses can be blocked by firewalls. An offline result does not always mean that a device is unavailable.
