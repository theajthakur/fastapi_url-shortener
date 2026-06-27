# URL Shortener

A small FastAPI-based URL shortener. It stores the original URL in a database, generates a short code, and redirects visitors from the short code back to the original link.

## Features

- Shortens valid `http://` and `https://` URLs
- Stores mappings with SQLAlchemy
- Redirects `/{short_code}` to the original URL
- Supports a configurable short-domain prefix through `SHORT_DOMAIN`

## Tech Stack

- FastAPI
- Uvicorn
- SQLAlchemy
- python-dotenv

## Project Structure

- `main.py` - application entry point
- `api/router.py` - router registration
- `api/endpoints/shorten.py` - create short URLs
- `api/endpoints/redirect.py` - resolve short codes and redirect
- `utils/database.py` - database engine and session setup
- `utils/models.py` - database model definitions
- `utils/url_id.py` - short code generator
- `utils/utility.py` - URL validation helper

## Requirements

- Python 3.10+
- A database connection string in `DATABASE_URL`

Because this repository does not include a `requirements.txt`, install the runtime dependencies manually:

```bash
pip install fastapi uvicorn sqlalchemy python-dotenv
```

If you plan to use SQLite, make sure your `DATABASE_URL` points to a valid SQLite database file, for example:

```bash
DATABASE_URL=sqlite:///./url_shortener.db
```

## Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=sqlite:///./url_shortener.db
SHORT_DOMAIN=https://bit.ly
```

- `DATABASE_URL` is required.
- `SHORT_DOMAIN` is optional. If it is not set, the app falls back to `https://bit.ly/` when returning the short URL.

## Run the App

```bash
python main.py
```

The server starts on `http://127.0.0.1:8000` with reload enabled.

## API Endpoints

### Health / test endpoint

`GET /short/`

Response:

```json
{"message":"Works!"}
```

### Create a short URL

`POST /short/`

Request body:

```json
{
  "url": "https://example.com"
}
```

Successful response:

```json
{
  "message": "Short URL created",
  "short_code": "https://bit.ly/Ab12C",
  "original_url": "https://example.com"
}
```

If the URL is invalid, the API returns:

```json
{"message":"Invalid url"}
```

### Redirect

`GET /{short_code}`

Example:

```text
GET /Ab12C
```

If the short code exists, the endpoint redirects to the stored original URL. If it does not exist, the API returns a `404` response.

## Notes

- Short codes are currently generated as 5-character alphanumeric strings.
- The `analytics.py` endpoint file exists but is empty in this version of the project.
- The database tables are created automatically when `main.py` starts.

## Example cURL Requests

Create a short URL:

```bash
curl -X POST http://127.0.0.1:8000/short/ \
  -H "Content-Type: application/json" \
  -d "{\"url\":\"https://example.com\"}"
```

Open a short code in the browser or via curl:

```bash
curl -I http://127.0.0.1:8000/Ab12C
```