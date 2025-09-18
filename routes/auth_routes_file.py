from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from . import auth_routes
from database import connect_to_db

@auth_routes.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        experience = request.form.get('experience')

        # Validating that all fields are filled out
        if not name or not email or not username or not password or not experience:
            flash('All fields are required!', 'danger')
            return render_template('Register.html')

        conn = connect_to_db()
        cursor = conn.cursor()

        try:
            cursor.execute("SELECT * FROM Users WHERE Username = %s OR Email = %s", (username, email))
            existing_user = cursor.fetchone()
            if existing_user:
                flash('Username or email already exists!', 'danger')
                return render_template('Register.html')

            # Insert new user into the database with default role as 'NetworkUser'
            cursor.execute(
                "INSERT INTO Users (Name, Email, Username, Password, Exper, Role) VALUES (%s, %s, %s, %s, %s, %s)",
                (name, email, username, password, experience, 'NetworkUser')  # Set default role
            )
            conn.commit()
            flash('Registration successful! You can now log in.', 'success')
            return redirect(url_for('auth_routes.login'))
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')  # Handle errors appropriately
        finally:
            cursor.close()
            conn.close()

    return render_template('Register.html')


@auth_routes.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('Username')
        print(username)
        password = request.form.get('Password')
        print(password)

        if validate_user(username, password):
            flash('Login successful!', 'success')
            return redirect(url_for('user_routes.dashboard'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('login.html')


def validate_user(username, password):
    conn = connect_to_db()
    cursor = conn.cursor()


    cursor.execute("SELECT id, Username, Password, Role FROM Users WHERE Username = %s", (username,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()
    print("Fetched user data:", user)
    if user:
        stored_userID = user[0]
        stored_username = user[1]
        stored_password = user[2]
        stored_role = user[3]

        if stored_password == password:
            session['User'] = stored_username
            session['role'] = stored_role
            session['id'] = stored_userID
            return True
    return False


@auth_routes.route('/logout')
def logout():
    session.pop('User', None)
    session.pop('role', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth_routes.login'))
