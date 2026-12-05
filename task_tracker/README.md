Task Tracker
This file is to keep track of tasks.

# Setup

1. Clone the repo:

```bash
git clone <your-repo-url> 
cd backend-project
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment:

```bash
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```
 
## Environment variables

1. Copy the example file:

   ```bash
   cp .env.example .env
   ```

2. Update `.env` with your own values for:

   - SECRET_KEY
   - DATABASE_URL
   - (any other vars you’re using)

The `.env` file is ignored by Git and should not be committed.

## Database migrations

Migrations are not set up yet for this project. Once models are added, this section will document how to initialize and run Flask-Migrate commands.

## Running with Docker Compose

1. **Prerequisites**
   - Docker and Docker Compose installed.

2. **Clone and set up**
   - Clone this repo and `cd` into `backend-project`:
     ```bash
     git clone <YOUR_REPO_URL>
     cd backend-project
     ```
   - Create a `.env` file with at least:
     - `JWT_SECRET=<some-dev-secret>`
     - (add any other env vars your app requires)

3. **Start the app and database**
   - From the `backend-project` folder:
     ```bash
     docker compose up --build
     ```
   - This starts:
     - `web` service (Flask API on `http://127.0.0.1:5001`)
     - `db` service (PostgreSQL 16, database `task_tracker`)

4. **Run database migrations**
   - In a second terminal, also in `backend-project`, run:
     ```bash
     docker compose exec web flask db upgrade
     ```
   - This applies the existing Alembic migrations to the Postgres database.

5. **Verify the app**
   - Health (protected, requires token):
     ```bash
     curl -i http://127.0.0.1:5001/health
     ```
     You should see a 401 response without a token.
   - Register a new user:
     ```bash
     curl -i -X POST http://127.0.0.1:5001/register \
       -H "Content-Type: application/json" \
       -d '{"email": "test@example.com", "password": "password123"}'
     ```
   - Log in to get a JWT:
     ```bash
     curl -i -X POST http://127.0.0.1:5001/login \
       -H "Content-Type: application/json" \
       -d '{"username_email": "test@example.com", "password": "password123"}'
     ```
   - Use the returned token with `/health`:
     ```bash
     curl -i http://127.0.0.1:5001/health \
       -H "Authorization: Bearer <PASTE_YOUR_TOKEN_HERE>"
     ```

6. **Stop the stack**
   - In the `docker compose up` terminal, press `Ctrl + C`.
   - Then run:
     ```bash
     docker compose down
     ```