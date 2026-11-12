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