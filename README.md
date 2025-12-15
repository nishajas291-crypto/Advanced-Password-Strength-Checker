
Advanced Password Strength Checker Tool v1.1

A robust Python CLI tool designed to evaluate the strength of passwords by applying advanced security rules. This tool helps developers, security professionals, and users enforce strong password policies to prevent weak, predictable, or easily guessable passwords.

Developed by Jas Nisha.

---

 Table of Contents

1. [Overview](#overview)  
2. [Features](#features)  
3. [Advanced Password Rules](#advanced-password-rules)  
4. [Installation](#installation)  
5. [Usage](#usage)  
6. [Examples](#examples)  
7. [Supported Platforms](#supported-platforms)  
8. [Contributing](#contributing)  
9. [License](#license)  
10. [Author](#author)  

---

 Overview

In today’s digital landscape, password security is critical. Weak passwords are a major source of account breaches. This tool:

- Enforces minimum length  
- Ensures diversity of character types 
- Detects common sequences and patterns  
- Provides clear, color-coded terminal feedback 

It is lightweight, cross-platform, and suitable for developers, security audits, or personal use.

---

 Features

- ✅ Interactive CLI: Prompt user to enter a password  
- ✅ Command-line argument support: Pass a password directly via terminal  
- ✅ Advanced sequence detection: Identifies numeric (`1234`), alphabetic (`abcd`), and keyboard patterns (`qwerty`, `asdf`)  
- ✅ Colored output: Uses `colorama` for immediate visual feedback  
- ✅ Cross-platform: Fully compatible with Windows, Linux, and macOS  
- ✅ Easy to extend: Additional patterns and rules can be added easily  

---

 Advanced Password Rules

| Rule | Description |
|------|-------------|
| Minimum Length | Password must be at least  12 characters long |
| Special Characters | Must include at least one special character (`!@#$%^&*`) |
| Uppercase & Lowercase Letters | Must include at least one uppercase and one lowercase letter |
| Numbers | Must include at least one numeric digit |
| Numeric Sequence Check | Detects and blocks consecutive numbers (`1234`, `5678`) |
| Alphabet Sequence Check | Detects and blocks consecutive letters (`abcd`, `wxyz`) |
| Keyboard Pattern Check | Detects common keyboard patterns (`qwerty`, `asdf`, `zxcv`) |

---
#supports any os
 Installation(Kali linux)

1. Clone this repository:

```bash
git clone https://github.com/nishajas291-crypto/Advanced-password-strength-checker.git

```
```Move into project directory
cd Advanced-password-strength-checker
```
```list all files the project directory
ls
password_checker.py
```
```Run the password strength checker tool using python
python password_checker.py
```
