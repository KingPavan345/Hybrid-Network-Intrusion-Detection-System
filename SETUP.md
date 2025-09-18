# Quick Setup Guide

Welcome! This guide will help you set up HNIDS-Flask on your local machine.

## Prerequisites

- Python 3.12 or higher
- MySQL Server 8.0+
- Administrator privileges (for packet capture)

## Setup Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure the Application

**Option A: Automated Setup (Recommended)**
```bash
python setup.py
```
This interactive script will:
- Generate a secure SECRET_KEY
- Create your `config.py` file
- Guide you through database configuration
- Test your database connection

**Option B: Manual Setup**
1. Copy the configuration template:
   ```bash
   # Windows
   copy config.sample.py config.py
   
   # Linux/Mac
   cp config.sample.py config.py
   ```

2. Generate a secure secret key:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

3. Edit `config.py` with your database details:
   ```python
   SECRET_KEY = "your_generated_secret_key_here"
   
   DB_CONFIG = {
       "host": "localhost",
       "user": "your_mysql_username", 
       "password": "your_mysql_password",
       "database": "NetworkIDS"
   }
   ```

### 3. Set Up Database

Create the MySQL database and tables:
```sql
CREATE DATABASE NetworkIDS;
USE NetworkIDS;

CREATE TABLE Users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Password VARCHAR(255) NOT NULL,
    Exper VARCHAR(100),
    Role ENUM('NetworkUser', 'SystemAdmin') DEFAULT 'NetworkUser'
);

CREATE TABLE Reports (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    report_text TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(id)
);
```

### 4. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Important Security Notes

- ✅ `config.py` is automatically excluded from git (in `.gitignore`)
- ✅ Never commit database credentials to the repository
- ✅ Use strong passwords for production deployments
- ✅ Run with administrator privileges for packet capture functionality

## Troubleshooting

**Database Connection Issues:**
- Ensure MySQL server is running
- Verify database credentials are correct
- Check that the `NetworkIDS` database exists

**Package Installation Issues:**
- Try installing packages individually: `pip install mysql-connector-python flask`
- Use a virtual environment to avoid conflicts

**Permission Issues (Packet Capture):**
- Run the application as administrator/root
- Install WinPcap (Windows) or ensure tcpdump access (Linux)

## Need Help?

- Check the full [README.md](README.md) for detailed documentation
- Review the configuration template in `config.sample.py`
- Ensure all prerequisites are installed

---

*Once setup is complete, refer to the main README.md for usage instructions and system architecture details.*