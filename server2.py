from http.server import HTTPServer, BaseHTTPRequestHandler
import sqlite3
from urllib.parse import parse_qs

# Step 1: Setup SQLite DB
def init_db():
    conn = sqlite3.connect("employees.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Step 2: HTTP Request Handler
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == '/':
            with open('employee_form.html', 'rb') as file:
                self.send_response(200)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                self.wfile.write(file.read())
        else:
            self.send_error(404, "Page not found")

    def do_POST(self):
        if self.path == '/submit':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = parse_qs(post_data.decode())

            name = data.get('name', [''])[0]
            email = data.get('email', [''])[0]
            department = data.get('department', [''])[0]
            salary = data.get('salary', ['0'])[0]

            conn = sqlite3.connect("employees.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO employees (name, email, department, salary) VALUES (?, ?, ?, ?)",
                           (name, email, department, float(salary)))
            conn.commit()
            conn.close()

            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"<h2>Employee registered successfully!</h2><a href='/'>Go Back</a>")
        else:
            self.send_error(404, "Page not found")

# Step 3: Start Server
if __name__ == "__main__":
    init_db()
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print("Server running at http://localhost:8000/")
    httpd.serve_forever()
