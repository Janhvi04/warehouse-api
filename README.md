# Warehouse Management System – Backend

A Django REST Framework API for managing warehouse locations, pallets, shuttle status, user roles, and warehouse occupancy history.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Django REST Framework Simple JWT

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_BACKEND_REPOSITORY_URL
cd warehouse-api
```

### 2. Create and activate a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Configure the following variables in your environment:

| Variable | Description |
|---|---|
| DJANGO_SECRET_KEY | Django secret key |
| DJANGO_DEBUG | Debug mode |
| DJANGO_ALLOWED_HOSTS | Allowed hostnames |
| SQLITE_PATH | SQLite database file path |
| EVAL_ADMIN_USERNAME | Demo admin username |
| EVAL_ADMIN_PASSWORD | Demo admin password |
| EVAL_AUDITOR_USERNAME | Demo auditor username |
| EVAL_AUDITOR_PASSWORD | Demo auditor password |
| EVAL_TECHNICIAN_USERNAME | Demo technician username |
| EVAL_TECHNICIAN_PASSWORD | Demo technician password |

See `.env.example` for the environment variable template. Set actual values in your environment; do not commit passwords or production secrets.

### 5. Run database migrations

```bash
python manage.py migrate --noinput
```

### 6. Generate demo data

Set the three demo passwords and run:

```bash
python manage.py seed_demo
```

This command prepares:
- 25 warehouse locations
- Sample pallets
- Shuttle information
- Seven days of occupancy history
- Admin, Auditor, and Technician demo accounts

The command can be run repeatedly to update existing demo records.

### 7. Start the development server

```bash
python manage.py runserver 127.0.0.1:8000 --noreload
```

API base URL:

```text
http://127.0.0.1:8000/
```

## Main API Endpoints

| Feature | Endpoint |
|---|---|
| Login | `/api/auth/login/` |
| Refresh token | `/api/auth/refresh/` |
| User management | `/api/auth/users/` |
| Warehouse locations | `/api/warehouse/locations/` |
| Load pallet | `/api/warehouse/load/` |
| Unload pallet | `/api/warehouse/unload/` |
| Shuttle status | `/api/warehouse/shuttle/` |
| Occupancy history | `/api/warehouse/history/` |

Authenticated API requests use JWT bearer tokens.

## User Roles

- **Admin:** Manage users, warehouse operations, and system data.
- **Auditor:** View warehouse information and occupancy history.
- **Technician:** Perform pallet loading and unloading operations.

## Database

SQLite is used as the default database. The database location can be configured using `SQLITE_PATH`.

## Notes

- Demo passwords must be supplied through environment variables.
- Never commit real passwords or production secret keys.
- Run migrations before seeding demo data.
