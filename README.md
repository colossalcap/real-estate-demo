# 🏠 Cloud-Native Real Estate Demo

A full-stack property listing web app I co-built with another intern during my **Solution Engineering internship at Oracle Singapore** (Sep 2022 – Feb 2023). It was a pre-sales demo for a real estate client. It was designed as a reusable template that the team could reskin for clients in other industries.

**Stack:** Python · Flask · Flask-WTF · cx_Oracle · Oracle Autonomous Database · Oracle Content Management · Oracle Integration Cloud · HTML/CSS/JS (Bootstrap)

---

## ✨ What it does

| Feature | How it works |
|---|---|
| **Property listings** | `app/database.py` reads the listing table in **Oracle Autonomous Database** through cx_Oracle. The Home and Explore pages show static sample listings |
| **Listing images from a headless CMS** | `/get-listing-images` pulls content items from the **Oracle Content Management** REST API, so marketing can update images without a redeploy |
| **AI image scanning on upload** | `/uploadFile` sends uploaded property photos to an **Oracle Integration Cloud** flow that calls a vision API to analyse the image |
| **Multi-page front end** | Home, Explore, Upload, Login and Sign-up pages, built with Jinja2 templates. Login and Sign-up are UI only, and Listing and Contact are empty placeholders |

## 🏗️ Architecture

```
Browser ──► Flask app            
              ├──► Oracle Autonomous Database   (listing table)        via cx_Oracle
              ├──► Oracle Content Management    (listing images)        via REST
              └──► Oracle Integration Cloud     (image-scanning flow)   via REST
```

## 📁 Project structure

```
real-estate-demo/
├── run.py                  # Entry point
├── app/
│   ├── __init__.py         # Flask app setup
│   ├── routes.py           # Page routes + OCM / OIC integrations
│   ├── database.py         # Oracle Autonomous DB connection
│   ├── forms.py            # Photo upload form
│   ├── templates/          # Jinja2 pages
│   └── static/             # CSS, JS, images
├── tests/                  # Route tests (Oracle services are mocked)
├── requirements.txt
└── .env.example            # Credentials template (never committed)
```

## 🚀 Running it locally

> You need your own Oracle Cloud tenancy (Autonomous DB, Content Management and Integration Cloud) to run it end to end. The original demo environment is no longer live.

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then fill in your Oracle credentials
flask run
```

The pages load without any Oracle credentials. The database, image listing and image scanning need them.

```bash
python -m app.database            # check the database connection and print the listings
pip install pytest && python -m pytest   # run the tests
```

**Oracle Instant Client:** download it with your database wallet in `network/admin` into `Oracle-client/instantclient_21_7`, or set `ORACLE_CLIENT_DIR` to point to it. Neither the client nor the wallet is committed to this repo.

## 📚 What I learned

- Connecting a Python web app to managed cloud services (database, headless CMS and integration platform) through their REST APIs
- Keeping credentials out of source control with environment variables
- Building a demo that can be reused across clients rather than one tied to a single customer

---

The UI is adapted from the [Modern Business](https://github.com/StartBootstrap/startbootstrap-modern-business) template by Start Bootstrap (MIT licence).

*Built by [Hanzalah Hisam](https://github.com/colossalcap) · Oracle Cloud Infrastructure Foundations Associate*
