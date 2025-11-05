# CONTACT BOOK

A simple terminal-based contacts book built with [Textual](https://github.com/Textualize/textual) and Python.  
It’s a fun little project to explore how Textual apps work — with a header, footer, and some basic interactivity.

## Features
- Dark mode toggle (press `m`)
- Clean TUI interface
- Built with Python + Textual framework

## Project Structure
contact_book/
│
├── contact_page/
│   ├── __init__.py
│   ├── __main__.py
│   ├── database.py
│   ├── contacts.tcss
│   └── tui.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── assets
    └── Screenshot 2025-11-05 203205.png

## Preview
![App Screenshot](assets/Screenshot 2025-11-05 203205.png)

## Installation
```bash
git clone https://github.com/raskotimagar/contact-book.git
cd contact_book
python -m venv venv
source venv\Scripts\activate  # or venv/bin/activate on Mac
pip install -r requirements.txt
