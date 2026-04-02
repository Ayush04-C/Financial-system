# Python Finance System Backend

Simple beginner level Django backend for finance tracking.

## Tech

- Python
- Django
- SQLite

## Folder Structure

- `financesys/` project settings and root URLs
- `finance/` single app with models, views, and API URLs

No extra app is required for this assignment. One app is enough and keeps the structure clean.

## Features Covered

- Financial records CRUD
- Record filters by type, category, date range
- Summary analytics
  - Total income
  - Total expenses
  - Current balance
  - Recent activity
  - Category wise breakdown
  - Monthly totals
- Basic user handling with roles
  - viewer
  - analyst
  - admin
- Role based behavior using `X-Role` request header
- Input validation and error responses
- SQLite persistence

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Base URL:

- `http://127.0.0.1:8000/api/`

## API Endpoints

- `GET /api/`
- `GET /api/users/` (admin)
- `POST /api/users/` (admin)
- `GET /api/records/` (viewer, analyst, admin)
- `POST /api/records/` (admin)
- `PUT /api/records/<id>/` (admin)
- `DELETE /api/records/<id>/` (admin)
- `GET /api/summary/` (viewer, analyst, admin)
- `GET /api/summary/details/` (analyst, admin)

## Required Header (Important)

Most API endpoints are protected by role checks. You must send `X-Role` in request headers.

Allowed header values:

- `X-Role: viewer`
- `X-Role: analyst`
- `X-Role: admin`

If header is missing, API returns:

```json
{
  "error": "X-Role header is required"
}
```

If header value is wrong, API returns:

```json
{
  "error": "Invalid role"
}
```

Important difference:

- Header `X-Role` = who is making the API request
- JSON `role` field (inside user body) = role to assign to the new user

Example for `POST /api/users/`:

- Header must be `X-Role: admin`
- Body can be:

```json
{
  "name": "Rahul",
  "role": "viewer"
}
```

Create record body example (`POST /api/records/` with `X-Role: admin`):

```json
{
  "user_id": 1,
  "amount": 2500,
  "type": "income",
  "category": "Salary",
  "date": "2026-04-02",
  "notes": "Monthly salary"
}
```

Record response now includes owner details:

```json
{
  "id": 1,
  "user_id": 1,
  "user_name": "Rahul",
  "amount": 2500.0,
  "type": "income",
  "category": "Salary",
  "date": "2026-04-02",
  "notes": "Monthly salary"
}
```

## Filters

Use query params on `/api/records/`:

- `type=income|expense`
- `category=Food` (case-insensitive, partial match)
- `start_date=YYYY-MM-DD`
- `end_date=YYYY-MM-DD`

Example:

- `/api/records/?type=expense&start_date=2026-04-01&end_date=2026-04-30`

## Assumptions

- Kept very simple and beginner friendly
- No advanced login system
- Roles are controlled by request header only
