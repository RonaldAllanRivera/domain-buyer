# Domain Buyer Automation

A full-stack web application that automates domain registration on `internetbs.net`, DNS configuration on `cloudflare.com`, and deployment linkage to the DigitalOcean-hosted CRM.

## Features

- **Guided Workflow**: Single dashboard to search, purchase, and provision domains end-to-end.
- **Multi-Provider Integrations**: InternetBS for registration, Cloudflare for DNS, DigitalOcean for CRM linkage.
- **Asynchronous Provisioning**: Background tasks handle long-running API operations with retries and status tracking.
- **Audit & Security**: Centralized logging, credential vaulting, and role-based access.

## Tech Stack

- **Frontend**: Vue 3, Vite, Pinia, Vue Router, TailwindCSS, Axios.
- **Backend**: Flask, SQLAlchemy, Marshmallow, Celery/RQ, PostgreSQL.
- **Infrastructure**: Redis (task queue), Docker (local dev), GitHub Actions (CI).

## Quick Start (Manual Setup)

```bash
# Clone repository
git clone https://github.com/your-org/domain-buyer.git
cd domain-buyer

# Prepare Python environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r backend/requirements.txt

# Install frontend dependencies
cd frontend
npm install
```

> Prefer the Docker workflow below for the fastest local start. The manual instructions above remain useful for running individual stacks without containers.

## Environment Configuration

The project uses a **single** `.env` file at the repository root.

1. Copy `.env.example` (coming soon) or populate `.env` with the following keys:
   ```dotenv
   # Application
   FLASK_APP=wsgi:app
   FLASK_ENV=development
   SECRET_KEY=change-me

   # Postgres (host-managed)
   POSTGRES_DB=domain_buyer_db
   POSTGRES_USER=domain_buyer_db
   POSTGRES_PASSWORD=91903
   POSTGRES_HOST=host.docker.internal
   POSTGRES_PORT=5434

   # InternetBS
   INTERNET_BS_API_KEY=
   INTERNET_BS_PASSWORD=

   # Cloudflare
   CLOUDFLARE_API_TOKEN=
   CLOUDFLARE_ACCOUNT_ID=

   # DigitalOcean
   DIGITALOCEAN_TOKEN=

   # Frontend / Vite
   VITE_API_BASE_URL=http://domain-buyer.test/api
   VITE_ALLOWED_HOSTS=domain-buyer.test,localhost
   VITE_DEV_SERVER_HOST=0.0.0.0
   VITE_DEV_SERVER_PORT=5173
   ```
2. Optionally supply `DATABASE_URL` if you prefer a single connection string; it overrides the derived Postgres values.
3. Ensure `.env` is **not** committed (`.gitignore` already excludes it).
4. For manual frontend development, create a symlink or copy the root `.env`:
   ```bash
   # From repo root (macOS/Linux)
   ln -s ../.env frontend/.env

   # Windows (PowerShell)
   New-Item -ItemType SymbolicLink -Path frontend/.env -Target ..\\.env
   ```

### Required Provider Credentials

- `INTERNET_BS_API_KEY` and `INTERNET_BS_PASSWORD`
- `CLOUDFLARE_API_TOKEN` (Zone.Zone, Zone.DNS, SSL/TLS permissions)
- `CLOUDFLARE_ACCOUNT_ID`
- `DIGITALOCEAN_TOKEN` (write access to Apps & Domains)

Store production credentials in a secrets manager; never hardcode them.

## Running the Application

### Docker (Recommended)

```bash
# From repo root
docker compose up --build
```

Services:
- `proxy`: http://domain-buyer.test (requires hosts entry)
- `frontend`: http://frontend:5173 (internal Vite dev server)
- `backend`: http://backend:5000 (internal Flask API)
- `redis`: Redis cache at localhost:6379

Containers mount the local source directories for hot reload.

#### Custom domain mapping

1. Add `127.0.0.1 domain-buyer.test` to your `/etc/hosts` (or Windows hosts file).
2. The Nginx proxy (`nginx/default.conf`) serves the Vue app at `/` and proxies `/api/*` to Flask.
3. Update `VITE_API_BASE_URL` in `.env` to `http://domain-buyer.test/api` for consistent API calls.
4. Ensure a PostgreSQL instance is running locally (see below); the backend connects using the credentials above.

##### Quick Postgres start (Docker)

If you do not already have Postgres installed, start a standalone container that matches the `.env` defaults:

```bash
docker run --name domain-buyer-postgres \
  -p 5434:5432 \
  -e POSTGRES_DB=domain_buyer_db \
  -e POSTGRES_USER=domain_buyer_db \
  -e POSTGRES_PASSWORD=91903 \
  -d postgres:16
```

The backend automatically builds its `SQLALCHEMY_DATABASE_URI` from these variables, so no manual `DATABASE_URL` export is required.

### Backend (Manual)

```bash
# From repo root
flask --app backend/wsgi.py run --debug
```

### Frontend (Manual)

```bash
cd frontend
npm run dev
```

Access the app at `http://localhost:5173` (default Vite port). The frontend proxies API requests to `http://localhost:5000/api`.

## Tests

```bash
# Backend tests
pytest

# Frontend tests
cd frontend
npm run test
```

## Project Structure

```text
backend/
  Dockerfile
  app/
    routes/
    services/
    models/
    utils/
  requirements.txt
frontend/
  Dockerfile
  vite.config.js
  tailwind.config.js
  postcss.config.cjs
  src/
    api/
    components/
    views/
    assets/
  package.json
docker-compose.yml
nginx/
  default.conf
PLAN.md
README.md
CHANGELOG.md
.dockerignore
.gitignore
.env

TailwindCSS is configured via `tailwind.config.js` and `postcss.config.cjs`; the dev server automatically rebuilds styles when you edit files under `frontend/src/`.

1. Configure production secrets (e.g., AWS Secrets Manager, Doppler).
2. Provision PostgreSQL, Redis, and container registry.
3. Deploy Flask backend (Docker or PaaS) and Vue frontend (static hosting).
4. Configure GitHub Actions to run tests, build artefacts, and deploy on merge to main.

## Contributing

- Create a feature branch from `main`.
- Write tests and ensure `npm run lint` / `flake8` pass.
- Submit a PR with a detailed description and update `CHANGELOG.md`.

## License

Specify license information here (MIT, Apache-2.0, etc.).
