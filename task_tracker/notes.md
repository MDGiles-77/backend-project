Project summary for Backend project – Task Tracker
 
This project is a Flask backend for a task_tracker app. The main thing it manages is tasks.

create_app is in __init__.py.
db = SQLAlchemy() is defined in extensions.py.
Routes / blueprint code live in routes.py.
Config uses DevelopmentConfig with SQLALCHEMY_DATABASE_URI = "sqlite:///dev.db" (so the DB is instance/dev.db).
I have not run flask db init yet and I have no migrations yet.
Unit 2 branch: (to be filled once you know it).
Last finished: basic Flask structure and config.
Next step: add a User model and set up the migration.
App factory: FLASK_APP=task_tracker:create_app
Dev DB: sqlite:///dev.db → instance/dev.db
User model: in task_tracker/models.py, imported in __init__.py
Migrations flow:
flask db init (once)
flask db migrate -m "add user model"
Check upgrade() in migrations/versions/...
flask db upgrade
DB inspection:
cd instance && sqlite3 dev.db
.tables, .schema user, PRAGMA table_info(user);
Core models:
 
User: fields → (e.g. id, email, password_hash, role, …)
Task: fields → (e.g. id, title, description, status, user_id, …)
Relationships: (e.g. “one user has many tasks”) → ???
 
Auth flow:
 
Registration route: ??? (method + path, like POST /auth/register)
Login route: ??? (e.g. POST /auth/login)
JWT claims included:
user id: ??? (claim name, like sub or user_id)
role / admin flag: ??? (e.g. role, is_admin, none yet)
Where auth is checked:
decorator name(s): ??? (e.g. @login_required, @jwt_required())
file: ??? (e.g. auth.py, routes.py)
 
Protected routes (current): For each route, fill one line like this:
 
METHOD PATH – allowed: who is allowed?
 
I have a User model in models.py
I have have routes that require a token/login such as:@bp.patch("/me")
@require_auth
def update_me():
    
## Auth verification notes

- Stored user.password_hash uses scrypt; DB row for test@example.com:

  `scrypt:32768:8:1$...` (full value in sqlite output)

- Incorrect password login test:

  ```bash
  curl -i -X POST http://127.0.0.1:5000/login \
    -H "Content-Type: application/json" \
    -d '{"username_email": "test@example.com", "password": "WRONG-PASSWORD"}'

Response: 401 UNAUTHORIZED with {"error":"invalid username or password"}
curl -i -X POST http://127.0.0.1:5000/login
 -H "Content-Type: application/json"
 -d '{"username_email": "test@example.com", "password": "WRONG-PASSWORD"}'

Core resource: Task (id, title, status, user_id FK → user.id; all required)
Migrations: latest revision 6a608ff7def7_add_task_model applied to sqlite:///dev.db
Verified tables: user, task

