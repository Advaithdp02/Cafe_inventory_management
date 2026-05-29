from flask import jsonify,request
from pydantic import ValidationError

from app.exceptions.not_found_exception import (
    NotFoundException
)

from app.exceptions.bad_request_exception import (
    BadRequestException
)
from app.services.log_service import LogService



def register_exception_handlers(app):

    @app.errorhandler(NotFoundException)
    def handle_not_found(error):

        return jsonify({
            "success": False,
            "message": error.message
        }), 404

    @app.errorhandler(BadRequestException)
    def handle_bad_request(error):

        return jsonify({
            "success": False,
            "message": error.message
        }), 400

    @app.errorhandler(ValidationError)
    def handle_validation(error):

        return jsonify({
            "success": False,
            "message": error.errors()
        }), 400

    @app.errorhandler(Exception)
    def handle_unexpected(error):
        LogService.error(
        message=str(error),
        method=request.method,
        endpoint=request.path
    )
        print(error)  
        return jsonify({
            "success": False,
            "message": "Internal server error"
        }), 500