from flask import Blueprint, jsonify
from app.services.log_service import LogService

log_bp = Blueprint(
    "logs",
    __name__,
    url_prefix="/logs"
)


@log_bp.get("")
def get_logs():
    """
    Get Application Logs
    ---
    tags:
      - Logs

    responses:
      200:
        description: List of application logs
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1

              level:
                type: string
                example: INFO

              method:
                type: string
                example: POST

              endpoint:
                type: string
                example: /inventory/upload

              service:
                type: string
                example: AIService

              message:
                type: string
                example: "AI recognized item: Coffee Beans"

              created_at:
                type: string
                example: 2026-05-30T10:25:00
    """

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