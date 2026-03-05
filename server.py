#!/usr/bin/env python3
"""
Simple HTTP server for the Scorecard application
Run this from the command line: python server.py
Then open http://localhost:8000 in your browser
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        return super().end_headers()

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

# Change to the script directory
os.chdir(Path(__file__).parent)

# Create server
with ReusableTCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
    url = f"http://localhost:{PORT}"
    print(f"🎯 Scorecard server running at {url}")
    print("Press Ctrl+C to stop the server")
    
    # Open browser automatically
    webbrowser.open(url)
    
    # Start server
    httpd.serve_forever()
