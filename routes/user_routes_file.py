from flask import render_template, session, redirect, url_for, current_app
from . import user_routes  # Import Blueprint from __init__.py

@user_routes.route('/dashboard')
def dashboard():
    # Debug: Print session contents
    print("Session contents:", session)

    if 'User' in session:  # Check if the user is logged in
        role = session.get('role')  # Get the user's role from the session
        print("User role:", role)

        try:
            if role == 'NetworkUser':
                return render_template('network_user_dashboard.html')  # Render NetworkUser dashboard
            elif role == 'SystemAdmin':
                return render_template('system_admin_dashboard.html')  # Render SystemAdmin dashboard
            else:
                print(f"Unknown role: {role}")
                return render_template('error.html', message="Unknown user role")
        except Exception as e:
            print(f"Error rendering dashboard: {str(e)}")
            return render_template('error.html', message="Error loading dashboard")

    print("User not in session, redirecting to login")
    return redirect(url_for('auth_routes.login'))  # Redirect to login if not logged in