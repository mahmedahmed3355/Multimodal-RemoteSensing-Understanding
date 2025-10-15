from fastapi import APIRouter
import socket
import datetime

router = APIRouter()

@router.get("/")
def healthcheck():
    """Health check endpoint."""
    return {
        "status": "healthy ✅",
        "server_time": datetime.datetime.utcnow().isoformat(),
        "host": socket.gethostname()
    }

