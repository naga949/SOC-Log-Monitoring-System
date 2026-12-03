# SOC Security Log Monitoring System

## Project Overview
This project is a beginner-friendly Python-based SOC log monitoring system that analyzes simulated login activities and detects repeated failed login attempts.

## Objectives
- Monitor login activities.
- Count successful and failed login attempts.
- Identify repeated failed login attempts by source IP.
- Generate security alerts for suspicious patterns.

## Technologies Used
- Python 3
- CSV
- Visual Studio Code
- Windows 11

## Project Structure
```text
SOC-Log-Monitor/
├── soc_analyzer.py
├── login_logs.csv
└── README.md
```

## How It Works
1. Reads login activity from a CSV file.
2. Processes each login event.
3. Counts successful and failed logins.
4. Groups failed attempts by source IP.
5. Generates an alert when an IP has at least 3 failed attempts.

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
py -3 soc_analyzer.py
```

## Sample Detection
The program detects repeated failed login attempts and reports the source IP and number of failed attempts.

## Learning Outcomes
- Python programming fundamentals
- CSV file handling
- Security log analysis
- Basic threat detection
- SOC monitoring concepts

## Limitations
This is an educational project using simulated data. It is not a production security monitoring system. Its detection rule is based on a simple count threshold and does not establish that an attack occurred.

## Future Improvements
- Add timestamp-based detection.
- Create a graphical dashboard.
- Integrate with a SIEM platform.
- Generate downloadable security reports.

## Author
Cybersecurity Graduate | Aspiring SOC Analyst