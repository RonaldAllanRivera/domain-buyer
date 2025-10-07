## Project Vision

Deliver a secure web application that automates registering domains on `internetbs.net`, connecting DNS through `cloudflare.com`, and attaching domains to the DigitalOcean-hosted CRM so the team can manage provisioning end to end from one dashboard.

## Architecture Overview

- **Frontend**: `frontend/` Vue 3 (Vite) SPA using Pinia for state, Vue Router for navigation, TailwindCSS for UI, Axios for API calls, single `.env` consumption via build-time injection.
- **Backend**: `backend/` Flask REST API with Blueprint modularization, SQLAlchemy ORM, service layer per provider, Celery or RQ for long-running setup tasks, unified `.env` for configuration.
- **Database**: PostgreSQL for persistent storage of domains, credentials metadata, job tracking.
- **Task Queue**: Redis-backed worker handling asynchronous provisioning flows and retries.
- **Secrets & Config**: Root `.env` managed locally, mapped to production secrets manager (e.g. AWS Secrets Manager) for deployment.

## Provider Integrations

- **InternetBS**: Domain availability lookup, domain registration, nameserver preset updates using official REST API (requires `INTERNET_BS_API_KEY` and password).
- **Cloudflare**: Zone creation, DNS record management, SSL settings via API Token with Zone.Zone, Zone.DNS, SSL permissions.
- **DigitalOcean**: App platform domain attachment workflow (`Nuxt-CMS` app) using API v2 token with write scope.

## Core Workstreams

1. Environment bootstrap: initialize Flask + Vue projects, configure shared `.env`, set up linting & formatting.
2. Authentication & RBAC: implement secure login (JWT) and role enforcement for provisioning actions.
3. Provider service layer: wrap each provider API with robust error handling, rate limiting, telemetry.
4. Provisioning orchestration: background jobs for domain purchase, DNS setup, and CRM binding.
5. Frontend UX: workflow wizard guiding through registration, DNS, and CRM connection with status tracking.
6. Observability: structured logging, metrics, and audit trails stored in the database.

## Milestones & Timeline

- **Milestone 1** (Week 1): Project scaffolding, CI pipeline, base auth, stub provider clients.
- **Milestone 2** (Week 2): InternetBS registration flow end to end with mock data, persistence layer online.
- **Milestone 3** (Week 3): Cloudflare DNS automation plus DigitalOcean domain attachment, asynchronous job processing.
- **Milestone 4** (Week 4): Polished UI/UX, role-based access, integration tests, production deployment checklist.

## Risks & Mitigations

- **Credential Security**: Adopt `.env` locally but mirror secrets to a managed store in staging/production; enforce vault-based retrieval in CI.
- **API Rate Limits**: Implement exponential backoff, caching of domain search results, and job retries with jitter.
- **Provider API Changes**: Abstract provider operations behind service interfaces with contract tests to detect breaking changes early.
- **User Error During Provisioning**: Provide guided wizard, pre-flight validation, and granular rollback where APIs support it.

## Next Actions

- **Scaffold Codebases**: Initialize Flask app factory, Vue 3 project structure, and shared tooling.
- **Set Up CI**: Configure GitHub Actions for lint, test, and build pipelines.
- **Design Data Model**: Model domain lifecycle states, provider credentials, and provisioning logs in PostgreSQL.
- **Prototype InternetBS Service**: Implement domain search and registration endpoints with mocked responses for local testing.
