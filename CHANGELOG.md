# Changelog

All notable changes to this project will be documented in this file.

## [0.1.0] - 2025-10-07

### Added

- Docker development environment: backend and frontend Dockerfiles, `.dockerignore`, and `docker-compose.yml` with Postgres/Redis services.
- README updates covering Docker workflow, environment overrides, custom domain proxy instructions, and project structure adjustments.
- Added Nginx reverse proxy configuration and docker-compose integration for `domain-buyer.test` local domain support.
- Added TailwindCSS configuration (Vite integration, PostCSS setup) and scaffolded Vue views.
- Updated `.gitignore` for Python/Flask and Vue/Node conventions; ensured `.env` usage documented for host-managed Postgres.

- Initial project documentation scaffold.
- Added unified environment configuration template (`.env`).
- Created `PLAN.md` outlining architecture and roadmap.
- Added `README.md` with setup instructions and project overview.

### Fixed

- Restored Flask configuration helper so `SQLALCHEMY_DATABASE_URI` is derived from `.env` when `DATABASE_URL` is absent, preventing backend crashes and downstream 502 responses.
- Expanded README with quick-start Postgres container instructions to align with the new connection flow.

---

Changelog format inspired by [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
