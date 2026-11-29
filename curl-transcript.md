# CRUD, Ownership, and Pagination – curl Transcript
Base URL: http://127.0.0.1:5000
export OWNER_TOKEN="..."      # user_id = 3
export OTHER_TOKEN="..."      # user_id = 4 (test2@example.com)
curl -i -X DELETE "http://127.0.0.1:5000/tasks/3" \
  -H "Authorization: Bearer $OWNER_TOKEN" \
  -H "Content-Type: application/json"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"success":"task deleted"}
curl -i -X POST "http://127.0.0.1:5000/tasks" \
  -H "Authorization: Bearer $OWNER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Ownership test task", "description": "Made by owner user", "status": "todo"}'
HTTP/1.1 201 CREATED
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"id":6,"status":"todo","title":"Ownership test task","user_id":3}
curl -i -X POST "http://127.0.0.1:5000/login" \
  -H "Content-Type: application/json" \
  -d '{"username_email": "test2@example.com", "password": "Secret456"}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"token":"<OTHER_TOKEN_HERE>","token_type":"Bearer"}
export OTHER_TOKEN="<OTHER_TOKEN_HERE>"
curl -i -X DELETE "http://127.0.0.1:5000/tasks/6" \
  -H "Authorization: Bearer $OTHER_TOKEN" \
  -H "Content-Type: application/json"
HTTP/1.1 403 FORBIDDEN
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"error":"not your task"}
curl -i "http://127.0.0.1:5000/tasks/6" \
  -H "Authorization: Bearer $OWNER_TOKEN"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"id":6,"status":"todo","title":"Ownership test task","user_id":3}
curl -i -X PATCH "http://127.0.0.1:5000/tasks/6" \
  -H "Authorization: Bearer $OWNER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Hacked?", "status": "done"}'
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"id":6,"status":"done","title":"Hacked?","user_id":3}
curl -i -X PATCH "http://127.0.0.1:5000/tasks/6" \
  -H "Authorization: Bearer $OTHER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Hacked?", "status": "done"}'
HTTP/1.1 403 FORBIDDEN
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"error":"not your task"}
curl -i "http://127.0.0.1:5000/tasks/6" \
  -H "Authorization: Bearer $OWNER_TOKEN"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"id":6,"status":"done","title":"Hacked?","user_id":3}
curl -i "http://127.0.0.1:5000/tasks?page=1&per_page=2" \
  -H "Authorization: Bearer $OWNER_TOKEN"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: application/json

{"items":[
  {"id":4,"status":"open","title":"Test task","user_id":3},
  {"id":5,"status":"OPEN","title":"Test task","user_id":3}
],
 "page":1,
 "pages":2,
 "per_page":2,
 "total":3}
Evidence:
 
At most per_page items → 2 tasks returned.
Pagination metadata: page, pages, per_page, total.
All tasks belong to the authenticated user (user_id: 3).
If you want to be extra careful, you can:
 
Replace <OTHER_TOKEN_HERE> with a generic placeholder before committing.
Add a short intro line at the top like:
“This transcript shows the real curl requests and responses used to verify CRUD, ownership, and pagination before commit 16f9214.”
