# QuoteFlow

QuoteFlow is a lightweight Flask application for managing clients and creating professional quotes with multiple line items.

[Live demo]([https://quoteflow.onrender.com](https://quoteflow-6m4i.onrender.com)) · [Source code](https://github.com/Flavio-Goecking/QuoteFlow)

> The free Render service may take a short time to wake up after a period of inactivity.

## Features

- Create, list, view, update, and delete clients.
- Look up Brazilian postal codes with ViaCEP.
- Look up international postal codes with Zippopotam.us.
- Store client location data in PostgreSQL.
- Create quotes associated with a client.
- Add and remove multiple quote items dynamically.
- Calculate item subtotals and the quote total automatically.
- Track issue and expiration dates.
- Apply versioned database migrations with Flask-Migrate and Alembic.
- Validate every push with GitHub Actions.
- Deploy automatically to Render after CI checks pass.

## Tech stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate / Alembic
- PostgreSQL on Neon
- Jinja2
- HTML, CSS, and JavaScript
- Gunicorn
- GitHub Actions
- Render

## Architecture

```text
Browser
   |
   v
Flask + Jinja2 on Render
   |
   +--> PostgreSQL on Neon
   |
   +--> ViaCEP (Brazil)
   |
   +--> Zippopotam.us (international)
```

The main data relationships are:

```text
Client 1 ---- N Quote 1 ---- N QuoteItem
```

## Running locally

### 1. Clone the repository

```bash
git clone https://github.com/Flavio-Goecking/QuoteFlow.git
cd QuoteFlow
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

QuoteFlow uses SQLite locally when `DATABASE_URL` is not defined.

Optional PowerShell configuration:

```powershell
$env:SECRET_KEY="development-secret"
$env:DATABASE_URL="postgresql://user:password@host/database?sslmode=require"
```

Never commit real database credentials or secret keys.

### 5. Apply migrations

```bash
flask --app app db upgrade
```

### 6. Start the application

```bash
flask --app app run --debug
```

Open `http://127.0.0.1:5000`.

## Database migrations

After changing a model, generate and apply a migration:

```bash
flask --app app db migrate -m "Describe the change"
flask --app app db upgrade
```

The `flask db init` command should only be used once when initially configuring migrations.

## Production

Production uses the following commands:

```text
Build: pip install -r requirements.txt
Start: flask --app app db upgrade && gunicorn app:app --bind 0.0.0.0:$PORT
Health check: /health
```

Required production environment variables:

```text
DATABASE_URL
SECRET_KEY
```

The deployment flow is:

```text
Push to main
   |
   v
GitHub Actions
   |
   v
Render build and migrations
   |
   v
Production deployment
```

## API integrations

### ViaCEP

Used for detailed Brazilian postal-code lookup.

### Zippopotam.us

Used for international postal-code lookup. Coverage and detail vary by country.

## Project structure

```text
QuoteFlow/
|-- migrations/
|-- models/
|   |-- client.py
|   |-- quote.py
|   `-- quote_item.py
|-- routes/
|   |-- clients.py
|   `-- quotes.py
|-- services/
|   `-- postal_code.py
|-- static/
|   `-- style.css
|-- templates/
|   |-- clients/
|   |-- quotes/
|   |-- base.html
|   `-- index.html
|-- app.py
|-- config.py
|-- extensions.py
|-- requirements.txt
`-- TODO.md
```

## Roadmap

Planned improvements include quote details and editing, status management, PDF generation, CSRF protection, automated tests, authentication, search, and pagination. See [`TODO.md`](TODO.md) for the complete roadmap.

## Status

QuoteFlow is under active development and currently serves as a portfolio project demonstrating Flask development, relational data modeling, external API integration, database migrations, CI/CD, and cloud deployment.
