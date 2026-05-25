# Sparctec E-commerce API

A simple FastAPI backend with MySQL, JWT authentication, and product CRUD.

## Setup

1. **Create a MySQL database** (tables are created automatically on startup):

   ```bash
   mysql -u root -p < scripts/init_db.sql
   ```

   Update `DB_NAME` in `.env` to match your database name.

2. **Configure environment** — copy `.env.example` to `.env` and set your values:

   ```bash
   cp .env.example .env
   ```

   Required variables: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `SECRET_KEY`.

3. **Install dependencies and run**:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

4. Open **http://localhost:8000/docs** for interactive API documentation.

## API Endpoints

### Auth

| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/signup` | Register (JSON body) |
| POST | `/auth/login` | Login (form: username + password) → JWT |
| GET | `/auth/me` | Current user (Bearer token) |

### Products

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/products` | No | List all products |
| GET | `/products/{id}` | No | Get one product |
| POST | `/products` | Yes | Create product |
| PUT | `/products/{id}` | Yes | Update (owner only) |
| DELETE | `/products/{id}` | Yes | Delete (owner only) |

## Example flow

1. **Signup**: `POST /auth/signup` with `{"email":"...","username":"...","password":"..."}`
2. **Login**: `POST /auth/login` with form fields `username` and `password`
3. **Create product**: `POST /products` with `Authorization: Bearer <token>` and product JSON
