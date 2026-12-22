# Group K - Odoo 19 ERP

## 1. Project Overview
Local development environment for the Group K Odoo 19 project.

## 2. Technologies
- Odoo 19.0
- PostgreSQL 16
- Docker Compose

## 3. Requirements
- Docker Desktop
- Git

## 4. Setup Instructions
1. Clone this repository.
2. Copy `.env.example` to `.env`.
3. Configure database credentials in `.env`.
4. Copy `config/odoo.conf.example` to `config/odoo.conf`.
5. Configure Odoo credentials.
6. Start the application:

   `docker compose up -d`

7. Open http://localhost:8070.

## 5. Project Structure
- `config/`: Odoo configuration.
- `custom_addons/`: Custom Odoo modules.
- `docs/`: Project documentation.
- `screenshots/`: Implementation screenshots.

## 6. Security
Do not commit `.env` or `config/odoo.conf`.
