# Finance Frontend (Next.js)

Very simple frontend for your Django finance backend.

## Run

1. Start backend first (Django on port 8000).
2. Open this folder in terminal.
3. Install dependencies.
4. Start Next.js dev server.

Commands:

npm install
npm run dev

Frontend URL:

http://localhost:3000

## How It Works

- This frontend sends all API calls to /api/*.
- Next.js rewrites /api/* to http://127.0.0.1:8000/api/*.
- Because of this, you can call backend from browser without CORS setup.

## Features Available

- Check backend status
- Get summary and summary details
- Get users and create users
- Get records with filters
- Create record
- Update record
- Delete record

## Header Role

The dropdown at the top controls X-Role header for all requests.
Use admin role for protected write endpoints.
