\# Log File Security Analyzer (Python)



A Python-based cybersecurity tool that analyzes system or server log files to

identify suspicious authentication activity, such as repeated failed login

attempts that may indicate brute-force attacks.



This project is designed using \*\*non-intrusive, ethical analysis techniques\*\*

and simulates how security teams monitor logs in government and enterprise

environments.



---



\## 🎯 Project Objective

To develop a lightweight log analysis tool that:

\- Parses authentication log entries

\- Detects multiple failed login attempts from the same IP address

\- Flags suspicious activity based on a configurable threshold

\- Generates a structured security analysis report



---



\## 🚀 Features

\- Detects repeated failed login attempts

\- Identifies potentially malicious IP addresses

\- Generates a readable security report

\- Uses realistic log formats

\- Beginner-friendly and extensible



---



\## 🛠️ Technologies Used

\- Python 3

\- File handling

\- `collections` module

\- Datetime handling



---



\## 📂 Project Structure

log-analyzer/

├── analyzer.py

├── sample.log

├── README.md

├── .gitignore

└── requirements.txt





---



\## ▶️ How to Run the Project



\### 1️⃣ Clone the Repository

```bash

git clone https://github.com/yourusername/log-analyzer.git

cd log-analyzer



2️⃣ Run the Analyzer

python analyzer.py



3️⃣ Output

After execution, a report file named report.txt will be generated containing:



Detected suspicious IP addresses



Number of failed login attempts



Timestamp of analysis







\###📄 Sample Output

LOG FILE SECURITY ANALYSIS REPORT

================================

Analysis Date: 2026-01-19



Suspicious IP Detected: 192.168.1.10

Failed Login Attempts: 3



Suspicious IP Detected: 10.0.0.5

Failed Login Attempts: 4







⚠️ Ethical Disclaimer



This project analyzes sample log data and performs only passive log

analysis. No real systems are accessed, attacked, or exploited. The project is

intended strictly for educational and learning purposes.







🔮 Future Enhancements



Time-based attack detection



Configurable threshold via command-line arguments



CSV / JSON report export



Visualization of attack patterns



Integration with SIEM tools (learning-level)











📌 Author



Anagh Khandelwal

Cybersecurity \& Digital Forensics Trainee











---



\## ✅ WHY THIS README IS PERFECT

✔ Clear objective  

✔ Professional tone  

✔ Govt \& NIC friendly  

✔ Explains what, why, and how  

✔ Ethical disclaimer included  

✔ Shows learning mindset  



---



\## 🧠 FINAL TIP 

git clone https://github.com/Khandelwalanagh/log-analyzer.git



