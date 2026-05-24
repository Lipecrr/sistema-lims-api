# sistema-lims-api

Backend API for the `sistema-lims-ng` frontend.

## Overview

This project is a FastAPI backend with a modular domain-driven structure.
It exposes REST routes for `pacientes` and `recepcionistas`, and it is configured to work with the Angular frontend on `http://localhost:4200`.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the environment:
   - Windows:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy the example env file:
   ```bash
   copy .env.example .env
   ```
   or on macOS/Linux:
   ```bash
   cp .env.example .env
   ```

## Run

Start the API server on port `8080`:

```bash
uvicorn --app-dir src sistema_lims_api.principal:app --reload --host 0.0.0.0 --port 8080
```

## Notes

- The API will create its database automatically using the configured `DATABASE_URL`.
- Swagger is available in development mode at `http://localhost:8080/docs`.
- CORS is configured for `http://localhost:4200`.

## Available routes

- `GET /pacientes`
- `POST /pacientes`
- `GET /pacientes/{id}`
- `PUT /pacientes/{id}`
- `DELETE /pacientes/{id}`
- `PUT /pacientes/{id}/ativar`

- `GET /recepcionistas`
- `POST /recepcionistas`
- `GET /recepcionistas/{id}`
- `PUT /recepcionistas/{id}`
- `DELETE /recepcionistas/{id}`
- `PUT /recepcionistas/{id}/ativar`
