"""
ASGI wrapper for Flask app to run with Uvicorn directly
"""
from asgiref.wsgi import WsgiToAsgi
from app import app

# Convert WSGI app to ASGI
asgi_app = WsgiToAsgi(app)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(asgi_app, host="0.0.0.0", port=5000, reload=True)
