````markdown
# 🔐 Password Strength Checker

A Python-based cybersecurity tool that evaluates password strength using multiple security metrics instead of relying only on password length.

The application analyzes password composition, calculates password entropy, estimates offline brute-force crack time, and checks whether the password appears in a local database of commonly used passwords.

---

## ✨ Features

- ✅ Password length validation
- ✅ Uppercase letter detection
- ✅ Lowercase letter detection
- ✅ Number detection
- ✅ Special character detection
- ✅ Password scoring (0–5)
- ✅ Password strength classification (LOW / MEDIUM / HIGH)
- ✅ Password entropy calculation
- ✅ Offline brute-force crack time estimation
- ✅ Common password detection
- ✅ Modular Python architecture

---

## 📂 Project Structure

```text
password-strength-checker/
│
├── main.py
├── checker.py
├── entropy.py
├── cracktime.py
├── breach.py
├── common_passwords.txt
└── README.md
```

---

## 🛡️ Security Checks

The application performs the following security checks:

- Minimum password length (8 characters)
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters
- Password entropy
- Estimated brute-force crack time
- Common password detection

---

## 📊 Sample Output

```text
================================================================================
                            PASSWORD SECURITY REPORT
================================================================================

Password Length           : 13 characters (Minimum required: 8)
Uppercase Letters         : ✓ Present
Lowercase Letters         : ✓ Present
Numbers                   : ✓ Present
Special Characters        : ✓ Present

--------------------------------------------------------------------------------

Password Score            : 5/5
Password Strength         : HIGH

--------------------------------------------------------------------------------

Entropy                   : 85.20 Bits

Estimated Crack Time      : 2 years, 104 days, 5 hours, 30 minutes

--------------------------------------------------------------------------------

Common Password           : No

Breach Status             : SAFE
Password was not found in the local password database.

================================================================================
```

---

## 🧠 Concepts Used

- Python
- Regular Expressions (`re`)
- Mathematics (`math`)
- Password Entropy
- Brute-force Attack Estimation
- File Handling
- Modular Programming

---

## ⚙️ Requirements

- Python 3.x
- No external libraries required (uses only Python Standard Library)

---

## ▶️ Run the Project

### Windows

```bash
python main.py
```

### Linux / macOS

```bash
python3 main.py
```

---

## 👨‍💻 Author

**Saransh Rawat**

Cybersecurity Enthusiast • Python Developer • Aspiring Security Analyst
````
