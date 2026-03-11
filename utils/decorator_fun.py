from functools import wraps
from flask import flash, session, redirect, url_for, request

def login_required(view_func):

    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            # Keep the original destination so we can redirect back after login
            return redirect(url_for("login", next=request.full_path))
        return view_func(*args, **kwargs)
    return wrapper



###################### Role Controller function #################
def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if "id" not in session:
                flash("Please login first", "warning")
                return redirect(url_for("/login"))

            if session.get("role") not in roles:
                flash("Access denied", "danger")
                return redirect(url_for("/dashboard"))

            return view(*args, **kwargs)
        return wrapped
    return decorator