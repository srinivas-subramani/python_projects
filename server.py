##indexhttp.html form request to the api call and reasponse


from http.server import BaseHTTPRequestHandler, HTTPServer  # HTTP classes to build server
import urllib.parse  # To parse form data
import requests      # To make the API call
import os            # To read local HTML file

# Create a custom HTTP request handler
class MyHandler(BaseHTTPRequestHandler):

    # Handle GET request (serving the HTML form)
    def do_GET(self):
        if self.path == '/':
            # Serve the index.html form
            self.send_response(200)  # 200 OK
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            # Read and send the HTML file content
            with open('index.html', 'rb') as f:
                self.wfile.write(f.read())  # Send file content to browser

        else:
            self.send_error(404, "Page not found")  # Handle other paths

    # Handle POST request (form submission)
    def do_POST(self):
        if self.path == '/get-activity':
            # Get content length to read form data
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)  # Read raw POST data

            # Decode and parse the form data
            form_data = urllib.parse.parse_qs(post_data.decode())
            activity_type = form_data.get('type', [''])[0]  # Get 'type' field

            # Call the public API with the activity type
            # api_url = f'https://www.boredapi.com/api/activity?type={activity_type}'
            # response = requests.get(api_url)
            # data = response.json()  # Convert JSON response to Python dict
            
            # With this for testing (fake API response):
            data = {
                "activity": "Read a book on Python networking",
                "type": activity_type
            }
            # Build HTML response
            self.send_response(200)  # 200 OK
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            # Prepare HTML output with result
            html = f"""
            <html>
                <head><title>Activity Result</title></head>
                <body>
                    <h1>Activity Suggestion</h1>
            """

            if 'activity' in data:
                html += f"""
                    <p><strong>Activity:</strong> {data['activity']}</p>
                    <p><strong>Type:</strong> {data['type']}</p>
                """
            else:
                html += "<p style='color:red;'>No activity found or invalid type.</p>"

            html += """
                    <br><a href="/">Search Again</a>
                </body>
            </html>
            """

            # Send the final HTML page to the client
            self.wfile.write(html.encode())
        else:
            self.send_error(404, "Page not found")

# Define the server address and port
HOST = 'localhost'
PORT = 8080

# Create and start the server
with HTTPServer((HOST, PORT), MyHandler) as server:
    print(f"Server running at http://{HOST}:{PORT}")
    server.serve_forever()  # Keep the server running
