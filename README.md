# Local CRM / Contact Management System (Python)

**Author:** <Isaac Oyeniran>  
**Target Role:** Junior Python / Backend Developer  
**Project Type:** Portfolio / Learning Project  
**Storage:** Local CSV (File-based, no database)

---

## 📌 Overview

This project is a local, file-based CRM (Customer Relationship Management) system written in Python.

It allows users to manage company and individual contacts (B2B and C2C) using a clean, modular architecture and a command-line interface.

The main goals of this project are to demonstrate:
- Clean Python project structure
- Separation of concerns
- Data modeling
- Local persistence using CSV
- Search and export functionality
- Expandability for future features and UI layers

---

## ✨ Features

- Add company/contact records
- Read and display all stored contacts
- Search contacts by any column or globally
- Export search results to CSV on the Desktop
- UUID-based unique identifiers
- Automatic timestamps (`created_at`, `updated_at`)
- Clean layered architecture
- UI abstraction (custom UI can be plugged in later)

---

## 📂 Project Structure

```text
app/
  main.py              # Application entry point
  cli.py               # CLI controller + UI abstraction
  models/
    contact.py         # Contact data model
    phone.py           # Phone model (future extension)
  services/
    contact_service.py # Business logic (validation, search)
    export_service.py  # CSV export logic
  storage/
    csv_repo.py        # CSV persistence layer
    paths.py           # File system paths (CSV, Desktop)
  __init__.py
