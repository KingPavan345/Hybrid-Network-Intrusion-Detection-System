# Configuration file template for HNIDS-Flask
# Copy this file to config.py and update with your actual values

SECRET_KEY = "your_secret_key_here_change_this_in_production"

DB_CONFIG = {
    "host": "localhost",
    "user": "your_mysql_username",
    "password": "your_mysql_password",
    "database": "NetworkIDS"
}

# Additional configuration options can be added here as needed
# For production deployment, ensure you use strong passwords and secure configurations