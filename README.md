# MoviWeb App

MoviWeb is a Flask web app for keeping a list of favorite movies. Create a profile, search for a movie by title, and the app fetches its details from OMDb and saves them to SQLite.

**Live demo:** [Open MoviWeb](https://nafif92.pythonanywhere.com)

I built this project for the Masterschool GenAI Engineering program. It turns a command-line movie app into a web app with HTML forms, a database, and a responsive layout.

## Features

- Create and select a profile.
- Add a movie by title using the OMDb API.
- View saved movies with their posters, release years, and directors when available.
- Edit a saved title without making another OMDb request.
- Delete a movie from the selected profile without affecting other profiles.
- View movies in a responsive card layout.

**Demo note:** Profiles are not password-protected accounts. Please use fictional names and demo data on the public site.

## Built with

| Tool | Purpose |
| --- | --- |
| Python and Flask | Handle pages and form submissions |
| Flask-SQLAlchemy and SQLite | Store profiles and saved movies |
| Jinja, HTML, and CSS | Render pages and style movie cards |
| Requests and OMDb | Look up movie details by title |
| Flask-WTF | Protect form submissions with CSRF tokens |
| PythonAnywhere | Host the live demo |

## Run locally

### 1. Clone the repository

Copy the HTTPS URL from this repository’s **Code** menu and substitute it for `YOUR_REPOSITORY_URL`:

```bash
git clone https://github.com/nafifrahman/MoviWebApp.git MoviWebApp
cd MoviWebApp
```

### 2. Create and activate a virtual environment

**Windows (Git Bash):**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**macOS or Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure your environment variables

Create a file named `.env` next to `app.py`:

```dotenv
SECRET_KEY=replace_with_a_generated_secret
OMDB_API_KEY=replace_with_your_activated_omdb_key
```

Generate a value for `SECRET_KEY` by running:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output into `.env` after `SECRET_KEY=`. For `OMDB_API_KEY`, request a key from the [OMDb API key page](https://www.omdbapi.com/apikey.aspx) and activate it using the link in your email. Never commit your real `.env` file to GitHub.

### 4. Initialize the database and start Flask

Run these commands from the folder containing `app.py`:

```bash
python -m flask --app app init-db
python -m flask --app app run --debug
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Create a demo profile, click its name, and try adding `Titanic`. The local database is separate from the live demo’s database.

## Project structure

```text
MoviWebApp/
├── app.py              # Flask routes, configuration, and error handlers
├── models.py           # User and Movie database models
├── data_manager.py     # Database queries and changes
├── omdb_client.py      # Movie lookups and API error handling
├── requirements.txt    # Python dependencies
├── static/
│   └── style.css       # Layout and styling
└── templates/          # Shared layout, pages, and error templates
```

## How it works

When you submit a movie title, Flask sends it to the OMDb helper. If the lookup succeeds, the data manager saves a movie entry linked to the selected profile. If the lookup fails, the app shows a message and doesn’t save a movie.

Each profile has its own saved entries. Two profiles can both save *Titanic*, and renaming or deleting one entry won’t change the other.
