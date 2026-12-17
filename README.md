# Yaswanth Vavilapalli — Portfolio

A Warm Archival Paper editorial personal portfolio built with **Django**, **Tailwind CSS**, **HTMX**, and **Alpine.js**, driven by structured JSON data files and configured for Vercel serverless deployment.

## Project Structure

```text
portfolio/
├── config/                 # Django project settings, URLs, and Vercel-ready WSGI entrypoint
├── portfolio/              # Main app (views, ContactForm, ContactMessage model, JSON loader, tests)
├── data/                   # JSON-driven content (edit these to update the site in seconds)
│   ├── profile.json        # Personal details, education, coursework, social links
│   ├── projects.json       # Featured and GitHub-linked projects with category filtering
│   ├── skills.json         # Technical skills grouped across 4 domains
│   └── achievements.json   # Certifications, hackathons, and highlights
├── templates/              # Modular Django templates & HTMX partials
├── static/                 # Custom CSS tokens, JS, and SVG favicon
├── vercel.json             # Vercel @vercel/python routing configuration
├── requirements.txt
└── manage.py
```

## Setup & Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.

## Deploy on Vercel

1. Push this repository to GitHub (`https://github.com/yaswanth8297/portfolio`).
2. Import the repository in **Vercel** (`Add New... -> Project`) with **Framework Preset: Other** (uses `vercel.json` and `config/wsgi.py`).
3. Optional environment variables in Vercel Project Settings:
   - `DJANGO_SECRET_KEY`: a strong random production secret key.
   - `DJANGO_ALLOWED_HOSTS`: add any custom domain (defaults to `.vercel.app,localhost,127.0.0.1`).
   - `DJANGO_CSRF_TRUSTED_ORIGINS`: add `https://your-custom-domain.com` if using a custom domain.

## Adding or Updating Content

- **Add a project:** Append a JSON object to `data/projects.json` with `slug`, `title`, `badge`, `category`, `categories`, `category_label`, `year`, `featured`, `highlight`, `summary`, `description`, `features`, `tech_stack`, `live_url`, and `repo_url`.
- **Add Email / LinkedIn:** Fill in `"email"` and `"linkedin"` under `"links"` in `data/profile.json`.

## Running Tests

```powershell
python manage.py test
```
