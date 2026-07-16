# VortexTech Cybersecurity Internship - Week 2: Hands-On with Basic Security Tools

## Overview
This repository contains deliverables for Week 2 of the VortexTech Cybersecurity Internship track. It covers password strength evaluation and local port scanning with service detection.

---

## 1. Password Strength Evaluator (password_checker.py)

### Features
- Blacklist verification against high-risk default passwords (123456, password, etc.).
- Length check (minimum 8 characters).
- Structural checks: Uppercase, Lowercase, Digits, and Special Characters.
- Real-time feedback generation.

### Terminal Test Output
`	ext
Testing Password: 123456
Rating  : Very Weak
Feedback: This is a common password! Pick something unique.

Testing Password: P@ssword2026!
Rating  : Strong
Feedback: Great job! Password meets all criteria.
@
