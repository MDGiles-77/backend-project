## Run with Docker
A Flask backend API for a task-tracking app with JWT auth and per-user task ownership.

1. Clone this repository:

   ```bash
   git clone https://github.com/MDGiles-77/backend-project.git
   cd backend-project
   ```
 
2. Create your `.env` file from the example:

   ```bash
   cp .env.example .env
   ```

   Then open `.env` and fill in the required values (for example, `JWT_SECRET`, database URL if needed, etc.).

3. Build and start the services with Docker Compose:

   ```bash
   docker compose up --build
   ```

4. Once everything is running, the API will be available at:

   ``` text
   http://127.0.0.1:5000
   ```
