from app.extensions.db import db
from app.models.app_log import AppLog


class LogRepository:

    @staticmethod
    def create(log):

        db.session.add(log)
        db.session.commit()

        return log
    @staticmethod
    def get_all():
        return AppLog.query.order_by(
            AppLog.id.desc()
        ).all()