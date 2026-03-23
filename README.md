# 💰 Personal Finance Tracker

A web application for tracking income and expenses, built with Flask and SQLite.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0+-green)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- ➕ Add income and expense transactions
- 🏷️ Categorize transactions (food, rent, entertainment, etc.)
- 📊 Dashboard with spending summary and charts
- 🗑️ Edit and delete transactions
- 📅 Filter by date range
- *More features coming soon: budgets, export to CSV, monthly reports*

## Quick Start

### Prerequisites
- Python 3.10 or higher
- pip

### Setup (Mac)

1. **Clone the repo**
   ```bash
   git clone https://github.com/YOUR_USERNAME/finance-tracker.git
   cd finance-tracker
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database**
   ```bash
   python init_db.py
   ```

5. **Run the app**
   ```bash
   python app.py
   ```
   Visit `http://localhost:5000` in your browser.

## Project Structure

```
finance-tracker/
├── app.py                  # Main Flask application
├── init_db.py              # Database setup script
├── requirements.txt        # Python dependencies
├── README.md
├── .gitignore
├── database/
│   └── schema.sql          # Database table definitions
├── static/
│   └── style.css           # CSS styling
└── templates/
    ├── base.html           # Base template (shared layout)
    ├── index.html          # Dashboard / home page
    └── add.html            # Add transaction form
```

## Tech Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite (lightweight, file-based database)
- **Frontend**: HTML, CSS, Jinja2 templates
- **Charts**: Chart.js

## Roadmap

- [x] Add and view transactions
- [x] Categorize transactions
- [x] Spending summary dashboard
- [ ] Edit and delete transactions
- [ ] Filter by date range and category
- [ ] Monthly budget feature
- [ ] Export to CSV
- [ ] Deploy to Render or Railway

## License

MIT
