# Real Estate Demo

[![Tests](https://github.com/colossalcap/real-estate-demo/actions/workflows/tests.yml/badge.svg)](https://github.com/colossalcap/real-estate-demo/actions/workflows/tests.yml)

A property listing website built with Flask and Oracle Cloud. I co-built it with another intern during my Solution Engineering internship at Oracle Singapore (September 2022 to February 2023).

It was a pre-sales demo for a real estate client, designed so the team could rebrand it for clients in other industries.

![The Explore page, showing the search filters and property listings](docs/explore.jpg)

## What it does

- **Browse properties.** The Home and Explore pages show listings, agents and search filters, and work on phones and desktops.
- **Manage images without a redeploy.** Listing images are read from Oracle Content Management, so a marketing team can change them without touching the code.
- **Scan uploaded photos.** Photos are sent to an Oracle Integration Cloud flow, which calls a vision API to analyse them.
- **Read listings from a database.** A small module reads the listing table in Oracle Autonomous Database.

### What is live and what is a mock-up

This was a sales demo, so some of it is for show:

| Part | Status |
|---|---|
| Image list and photo scanning | Call the real Oracle services when configured |
| Database module | Reads the real table, but is run on its own and does not feed the pages |
| Listings and agents on the pages | Sample data in `app/sample_data.py` |
| Search filters, login and sign-up | Interface only |

The original Oracle environment has been shut down. The website still runs without it.

## Run it locally

You need Python 3.10 or newer.

```bash
git clone https://github.com/colossalcap/real-estate-demo.git
cd real-estate-demo
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
flask run
```

Open <http://localhost:5000>. No Oracle account is needed to view the pages.

### Connect your own Oracle services

Copy `.env.example` to `.env` and fill in the services you want to use. Each one is optional.

| Service | Settings | Used by |
|---|---|---|
| Content Management | `OCM_BASE_URL`, `OCM_USER`, `OCM_PASSWORD` | `/get-listing-images` |
| Integration Cloud | `OIC_SCAN_URL`, `OIC_USER`, `OIC_PASSWORD` | `/uploadFile` |
| Autonomous Database | `ORACLE_DB_USER`, `ORACLE_DB_PASSWORD`, `ORACLE_DB_DSN` | `python -m app.database` |

If your database requires a wallet, also set `ORACLE_WALLET_DIR` and `ORACLE_WALLET_PASSWORD`. Oracle Instant Client is not needed.

If Content Management or Integration Cloud is not configured or is down, the website shows a clear message instead of crashing.

## How it fits together

```mermaid
flowchart LR
    Browser --> Flask[Flask app]
    Flask -->|REST| OCM[Oracle Content Management<br>listing images]
    Flask -->|REST| OIC[Oracle Integration Cloud<br>photo scanning]
    Script[app.database] -->|python-oracledb| ADB[Oracle Autonomous Database<br>listing table]
```

```
app/
├── __init__.py       Creates the Flask app
├── routes.py         Pages and endpoints
├── oracle_cloud.py   Content Management and Integration Cloud clients
├── database.py       Autonomous Database queries
├── forms.py          Photo upload form
├── sample_data.py    Listings, agents and filter options
├── templates/        Jinja2 pages
└── static/           Styles and images
tests/                Page, upload and database tests
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

The Oracle services are mocked, so the tests need no credentials. They run on every push, on Python 3.10 and 3.14.

## What I learned

- Connecting a Python web app to a managed database, a headless CMS and an integration platform
- Keeping credentials out of source control
- Designing a demo that can be reused for different clients

## Credits

The interface is adapted from the [Modern Business](https://github.com/StartBootstrap/startbootstrap-modern-business) template by Start Bootstrap (MIT licence). Property photos are from [Pexels](https://www.pexels.com).

Built by [Hanzalah Hisam](https://github.com/colossalcap) and a fellow Oracle intern.
