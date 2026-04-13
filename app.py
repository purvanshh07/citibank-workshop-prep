import json
import os
from pymongo import MongoClient
from http.server import BaseHTTPRequestHandler, HTTPServer

def main():
    # 1. Database Connection (Local MongoDB)
    client = MongoClient("mongodb+srv://root:root@cluster0.xe8axva.mongodb.net/?appName=Cluster0")
    db = client['citibank_hackathon']
    collection = db['transactions']

    # 2. Define the API Routes
    class SimpleAPIHandler(BaseHTTPRequestHandler):
        
        # Handle CORS for React
        def do_OPTIONS(self):
            self.send_response(200, "ok")
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header("Access-Control-Allow-Headers", "X-Requested-With, Content-type")
            self.end_headers()

        # Handle GET requests (React fetching the table data)
        def do_GET(self):
            records = list(collection.find({}, {'_id': 0}))
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(records).encode('utf-8'))

        # Handle POST requests (React saving a new transaction)
        def do_POST(self):
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            body = json.loads(post_data) if post_data else {}
            collection.insert_one(body)
            
            self.send_response(201)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({"message": "Successfully saved!"}).encode('utf-8'))

   # 3. Start the Server (Cloud Optimized)
    port = int(os.environ.get("PORT", 8000))
    server_address = ('0.0.0.0', port) # 0.0.0.0 allows external cloud traffic
    server = HTTPServer(server_address, SimpleAPIHandler)
    print(f"API Server running on port {port}...")
    server.serve_forever()

if __name__ == '__main__':
    main()