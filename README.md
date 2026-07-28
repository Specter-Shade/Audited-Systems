# 🛡️ Audited Systems

A Python-based command-line application that performs a basic system security audit by checking password strength, firewall status, antivirus availability, and operating system updates.

---

## Features

- Password strength verification
- Firewall status check
- Antivirus status check
- Operating system update check
- Security score calculation
- Overall security status
- Security recommendations
- Command-Line Interface (CLI)

---

## Technologies Used

- Python 3.x
- Standard Library Only

---

## Project Structure

```
Audited-Systems/
│
├── main.py
├── audit_engine.py
├── utils.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
└── screenshots/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Specter-Shade/Audited-Systems.git
```

Move into the project directory:

```bash
cd Audited-Systems
```

Run the application:

```bash
python main.py
```

---

## Example

```
SYSTEM SECURITY AUDIT

Enter your password:
Admin@123

Is Firewall Enabled? (y/n): y
Is Antivirus Installed? (y/n): y
Is System Updated? (y/n): n

Audit Report

Strong Password          PASS
Firewall Enabled         PASS
Antivirus Installed      PASS
System Updated           FAIL

Security Score : 75/100
Overall Status : Moderately Secure
```

---

## Future Improvements

- Automatic firewall detection
- Automatic antivirus detection
- Automatic update detection
- PDF audit reports
- GUI version
- Log file generation

---

## Author

Nazir Ahmad

---

## License

This project is licensed under the MIT License.