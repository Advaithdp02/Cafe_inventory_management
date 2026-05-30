from flask import Blueprint

health_bp = Blueprint(
    "health",
    __name__
)

@health_bp.route("/health")
def health():
    """
    Health Check
    ---
    tags:
      - Health
    responses:
      200:
        description: API is running
    """
    return {
        "status": "healthy"
    }