#!/usr/bin/env python3
"""
Simple HTTP server for Telegram Mini Apps
Serves both Real Estate App and News Dashboard
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
from pathlib import Path

class MiniAppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.base_dir = Path(__file__).parent
        super().__init__(*args, directory=str(self.base_dir), **kwargs)
    
    def do_GET(self):
        # Route to correct app
        if self.path == '/' or self.path == '/real-estate':
            self.path = '/real-estate-app/index.html'
        elif self.path == '/news-dashboard':
            self.path = '/news-dashboard/index.html'
        
        # Add CORS headers for Telegram
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        
        super().do_GET()
    
    def end_headers(self):
        # Add security headers
        self.send_header('X-Frame-Options', 'ALLOWALL')
        super().end_headers()
    
    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

if __name__ == "__main__":
    PORT = 8080
    
    print("=" * 50)
    print("🌐 Telegram Mini Apps Server")
    print("=" * 50)
    print()
    print(f"✅ Server running at: http://localhost:{PORT}")
    print()
    print("📱 Apps:")
    print(f"   Real Estate: http://localhost:{PORT}/real-estate")
    print(f"   Dashboard:   http://localhost:{PORT}/news-dashboard")
    print()
    print("💡 Use ngrok for HTTPS:")
    print(f"   ngrok http {PORT}")
    print()
    print("Press Ctrl+C to stop")
    print()
    
    server = HTTPServer(('', PORT), MiniAppHandler)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
        server.shutdown()
