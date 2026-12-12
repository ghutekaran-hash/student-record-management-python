# student-record-management-python
A menu-driven Python Student Record Management System using file handling (w, r, a), datetime timestamps, and os module file verification.
# Student Record Management System (Python File Handling)

A lightweight, menu-driven Python 3 console application that manages student records using persistent text file storage. Built as part of the **Python for Cyber Security 11.0** curriculum, this project demonstrates safe file handling (`w`, `r`, `a`), automated audit timestamps (`datetime`), and file existence/size verification (`os`).

---

## Features

- **Create & Write Records (`w` mode):** Initializes `student_records.txt` and stores an initial student entry.
- **Append New Records (`a` mode):** Adds new student entries to the end of the file without overwriting existing data.
- **Display Stored Records (`r` mode):** Safely reads and prints all saved student records from disk.
- **Automated Timestamps (`datetime`):** Automatically stamps each record with the exact date and time (`YYYY-MM-DD HH:MM:SS`) it was added.
- **File Status & Size Check (`os`):** Uses `os.path.exists()` to prevent missing-file errors and `os.path.getsize()` to display the exact file size in bytes and KB.

---

## Project Structure

```text
student-record-management-python/
├── student_record_manager.py   # Main menu-driven Python script
├── student_records.txt         # Sample persistent text storage (generated at runtime)
└── README.md                   # Project documentation
```

---

## Prerequisites

- **Python 3.x** (uses only built-in standard libraries: `os` and `datetime` — no external packages required).

---

## How to Run

1. Clone this repository or download `student_record_manager.py`:
   ```bash
   git clone https://github.com/ghutekaran-hash/student-record-management-python.git
   cd student-record-management-python
   ```

2. Run the script in your terminal (Windows PowerShell, Command Prompt, or Linux/macOS):
   ```bash
   python student_record_manager.py
   ```
   *(On Linux/macOS, use `python3 student_record_manager.py`.)*

3. Follow the interactive menu:
   ```text
   ==========================================
      STUDENT RECORD MANAGEMENT SYSTEM
   ==========================================
   1. Create File & Store Record (Write Mode 'w')
   2. Add New Student Record     (Append Mode 'a')
   3. Display All Records        (Read Mode 'r')
   4. Check File Exists & Size   (os Module)
   5. Exit
   ```

---

## Sample Output (`student_records.txt`)

```text
=== STUDENT RECORD MANAGEMENT SYSTEM ===
Roll No: 1 | Name: Karan Ghute | Course: Python For Cyber Security 11.0 | Added On: 2026-12-12 13:23:32
Roll No: 2 | Name: Aniket | Course: Python For Cyber Security 11.0 | Added On: 2026-12-12 13:23:57
```

---

## Cybersecurity Relevance

The file handling and standard library patterns used in this project mirror real-world Python security scripting workflows:
- **`w` & `a` modes:** Generating scan reports and writing continuous audit logs.
- **`r` mode:** Parsing system, firewall, or web server logs for Indicators of Compromise (IoCs).
- **`datetime` & `os` modules:** Recording forensic event timelines and verifying file existence/size for log rotation and integrity checks.

---

## Author

**Karan Ghute**  
Cybersecurity & Ethical Hacking Student | ITvedant, Thane  
GitHub: [@ghutekaran-hash](https://github.com/ghutekaran-hash)
