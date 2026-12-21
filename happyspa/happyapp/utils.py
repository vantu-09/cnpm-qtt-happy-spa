from functools import wraps
from flask import flash, redirect, request, url_for
from flask_login import current_user


def role_required(*allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Vui lòng đăng nhập để truy cập chức năng này!', 'warning')
                return redirect(url_for('login_view', next=request.full_path))

            if not current_user.has_role(*allowed_roles):
                flash('Bạn không có quyền truy cập chức năng này!', 'danger')
                return redirect(url_for('index'))

            return f(*args, **kwargs)
        return decorated_function
    return decorator


def get_default_redirect_by_role(account):
    if account.has_role('Quản lý', 'Quản trị viên'):
        return url_for('manage')
    if account.has_role('Lễ tân'):
        return url_for('bookings')
    if account.has_role('Thu ngân'):
        return url_for('invoice')
    if account.has_role('Kỹ thuật viên'):
        return url_for('receipt_service')
    return url_for('index')