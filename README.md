# Apache Log Threat Analyzer

A Python based security log analysis tool designed to detect potential brute force login attempts from Apache access logs.

This project simulates basic Security Operations Center (SOC) analysis by identifying suspicious IP addresses based on repeated failed authentication attempts.

---

## Overview

Web servers generate access logs for every request received.  
This tool parses Apache style log files and identifies IP addresses with excessive failed login attempts (HTTP 401 responses).

The analyzer applies threshold based detection logic to flag potential brute force activity.

---

## Features

- Parses Apache access log format
- Extracts IP addresses and HTTP status codes
- Counts failed login attempts (401 responses)
- Detects suspicious IPs based on configurable threshold
- Sorts IPs by highest number of failed attempts
- Generates a structured security report

---

## Technologies Used

- Python 3
- File handling
- Dictionaries & data structures
- String parsing
- Sorting with lambda expressions

---

## Example Log Format

```
192.168.1.45 - - [01/Jun/2025:10:16:02 +0000] "POST /login HTTP/1.1" 401 214
```

Where:
- `192.168.1.45` → Source IP
- `401` → Unauthorized (failed login)

---

## Sample Output

```
==============================
   APACHE LOG ANALYSIS REPORT
==============================

Total Failed Login Attempts: 7

Suspicious IP Addresses:
------------------------------
[ALERT] 192.168.1.45 - 4 failed attempts
[ALERT] 10.0.0.3 - 3 failed attempts
------------------------------
```

---

## Detection Logic

- Each log line is parsed using string splitting
- HTTP status code `401` is treated as a failed login attempt
- IP addresses with failed attempts ≥ threshold (default: 3) are flagged
- Results are sorted by highest failure count

---

## Disclaimer

This project is developed for educational purposes only.  
It simulates basic log analysis and does not replace professional security monitoring tools.