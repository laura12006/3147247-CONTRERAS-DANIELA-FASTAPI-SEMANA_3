from datetime import datetime
from fastapi.responses import JSONResponse

def success_response(data, message="Operation completed successfully"):
    return JSONResponse({
        "success": True,
        "data": data,
        "message": message,
        "timestamp": datetime.utcnow().isoformat()
    })

def error_response(error_code, message, details=None):
    return JSONResponse({
        "success": False,
        "error_code": error_code,
        "message": message,
        "details": details or {},
        "timestamp": datetime.utcnow().isoformat()
    })
