from flask import Blueprint, jsonify
from app.services.log_service import LogService

log_bp = Blueprint(
    "logs",
    __name__,
    url_prefix="/logs"
)


@log_bp.get("")
def get_logs():

    logs = LogService.get_logs()

    return jsonify([
        {
            "id": log.id,
            "level": log.level,
            "method": log.method,
            "endpoint": log.endpoint,
            "message": log.message,
            "created_at": log.created_at,
            "service": log.service
        }
        for log in logs
    ])