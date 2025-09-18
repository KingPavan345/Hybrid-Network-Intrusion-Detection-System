#!/usr/bin/env python3
"""
HNIDS-Flask Setup Script
========================
This script helps users set up the HNIDS-Flask application on their local machine.
It creates the config.py file from the template and guides users through configuration.
"""

import os
import secrets
import shutil
import sys

def create_config_file():
    """Create config.py from config.sample.py template with user input."""
    
    print("HNIDS-Flask Setup Script")
    print("=" * 40)
    
    # Check if config.py already exists
    if os.path.exists('config.py'):
        overwrite = input("\n⚠️  config.py already exists. Overwrite? (y/N): ").lower()
        if overwrite != 'y':
            print("Setup cancelled.")
            return False
    
    # Check if config.sample.py exists
    if not os.path.exists('config.sample.py'):
        print("❌ Error: config.sample.py not found!")
        print("Make sure you're running this script from the project root directory.")
        return False
    
    print("\n Setting up configuration file...")
    
    # Generate secure secret key
    secret_key = secrets.token_hex(32)
    print(f" Generated secure SECRET_KEY")
    
    # Get database configuration from user
    print("\n  Database Configuration:")
    print("Please enter your MySQL database details:")
    
    db_host = input("Database host (default: localhost): ").strip() or "localhost"
    db_user = input("Database username (default: root): ").strip() or "root"
    db_password = input("Database password: ").strip()
    db_name = input("Database name (default: NetworkIDS): ").strip() or "NetworkIDS"
    
    # Create config.py content
    config_content = f'''# Configuration file for HNIDS-Flask
# This file contains sensitive information - do not commit to version control

# Flask Secret Key - used for session management and CSRF protection
SECRET_KEY = "{secret_key}"

# Database Configuration
DB_CONFIG = {{
    "host": "{db_host}",
    "user": "{db_user}",
    "password": "{db_password}",
    "database": "{db_name}"
}}

# Additional configuration options
# You can add more configuration parameters here as needed
# For production deployment, ensure you use strong passwords and secure configurations
'''
    
    # Write config.py file
    try:
        with open('config.py', 'w') as f:
            f.write(config_content)
        print("✅ config.py created successfully!")
    except Exception as e:
        print(f"❌ Error creating config.py: {e}")
        return False
    
    print("\n🔒 Security Reminders:")
    print("- config.py is already in .gitignore and won't be committed to version control")
    print("- Keep your database credentials secure")
    print("- For production, use a dedicated database user with limited privileges")
    
    return True

def check_dependencies():
    """Check if required dependencies are installed."""
    print("\n📦 Checking dependencies...")
    
    try:
        import flask
        print("✅ Flask installed")
    except ImportError:
        print("❌ Flask not installed")
        return False
    
    try:
        import mysql.connector
        print("✅ MySQL connector installed")
    except ImportError:
        print("❌ MySQL connector not installed")
        print("Run: pip install mysql-connector-python")
        return False
    
    print("✅ Core dependencies are installed")
    return True

def test_database_connection():
    """Test the database connection with the configured settings."""
    print("\n🧪 Testing database connection...")
    
    try:
        from database import connect_to_db
        conn = connect_to_db()
        conn.close()
        print("✅ Database connection successful!")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("\nPlease check:")
        print("- MySQL server is running")
        print("- Database credentials are correct")
        print("- Database 'NetworkIDS' exists")
        return False

def main():
    """Main setup function."""
    print("Welcome to HNIDS-Flask setup!")
    print("This script will help you configure the application for your local environment.")
    
    # Step 1: Create config file
    if not create_config_file():
        sys.exit(1)
    
    # Step 2: Check dependencies
    if not check_dependencies():
        print("\n💡 Install missing dependencies with:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    
    # Step 3: Test database connection
    test_db = input("\n🔍 Test database connection now? (Y/n): ").lower()
    if test_db != 'n':
        test_database_connection()
    
    print("\n Setup completed!")
    print("\nNext steps:")
    print("1. Ensure MySQL server is running")
    print("2. Create the NetworkIDS database and tables (see README.md)")
    print("3. Run the application: python app.py")
    print("\nFor detailed instructions, see the README.md file.")

if __name__ == "__main__":
    main()