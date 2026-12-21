from flask_admin import BaseView
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user


class AdminView(ModelView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated and current_user.has_role('Quản lý', 'Quản trị viên')


class BaseAdminView(BaseView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated and current_user.has_role('Quản lý', 'Quản trị viên')