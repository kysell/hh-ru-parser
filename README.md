# 🚀 Ultra-Fast HH.ru Vacancy Parser

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Selenium](https://img.shields.io/badge/Selenium-4.0+-green.svg)](https://selenium.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A high-performance Python web scraper for mass data collection from HH.ru job vacancies. Built with optimized Selenium for maximum speed and efficiency.

## ⚡ Performance Highlights

- **Blazing Fast**: 8-10 vacancies per second
- **Mass Scale**: Up to 100 pages (~2000 vacancies) in 2-5 minutes
- **Stealth Mode**: Advanced anti-detection bypass
- **Optimized**: 300% faster page loading with disabled images

## 🛠 Tech Stack

- **Selenium** - Browser automation
- **Chrome Driver** - Headless Chrome control
- **Stealth** - Anti-detection evasion
- **Pandas** - Data processing
- **Argparse** - Command-line interface

## 📦 Installation

### Prerequisites
- Python 3.8+
- Google Chrome browser
- ChromeDriver (auto-installed)

### Quick Setup
```bash
# Clone repository
git clone https://github.com/yourusername/hh-ru-parser.git
cd hh-ru-parser

# Install dependencies
pip install -r requirements.txt
🚀 Usage
Basic Command
bash
python parser.py "JavaScript developer"
Advanced Options
bash
# Limit pages
python parser.py "Python" --pages 20

# Headless mode
python parser.py "Java" --headless

# Custom profession + headless
python parser.py "Data Scientist" --pages 50 --headless
