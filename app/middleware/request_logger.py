from flask import request

from app.services.log_service import LogService


def register_request_logger(app):

    @app.before_request
    def log_request():

        LogService.info(
            message="Incoming request",
            method=request.method,
            endpoint=request.path
        )