import hashlib
import string
import sqlite3
from modules.logger import log_event

class LoginLogic:
    def __init__(self):
        self.conn = sqlite3.connect('users.db')
        self.cursor = self.conn.cursor()
        self.create_table()
        log_event("Database connected successfully") 


    def create_table(self):
        """Create users table if it doesn't exist"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT    UNIQUE NOT NULL,
                password TEXT    NOT NULL
            )
        ''')
        self.conn.commit()

    def hasher(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def password_strength(self, password):
        has_upper  = any(c in string.ascii_uppercase for c in password)
        has_lower  = any(c in string.ascii_lowercase for c in password)
        has_digit  = any(c in string.digits for c in password)
        has_symbol = any(c in string.punctuation for c in password)

        if not has_upper:
            return False, "Password must contain at least one uppercase letter!"
        if not has_lower:
            return False, "Password must contain at least one lowercase letter!"
        if not has_digit:
            return False, "Password must contain at least one number!"
        if not has_symbol:
            return False, "Password must contain at least one symbol (!@#$...)!"

        return True, "Password is strong!"
        
    def signup(self, username, password):
      
        if len(username) < 3:
            log_event(f"Signup failed - username too short: {username}")
            return False, "Username must be at least 3 characters!"
        if len(password) < 6:
            log_event(f"Signup failed - password too short - username: {username}")
            return False, "Password must be at least 6 characters!"
        
        strong, message = self.password_strength(password)
        if not strong:
            log_event(f"Signup failed - weak password - username: {username}")
            return False, message

        hashed = self.hasher(password)
        try:
            self.cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed)
            )
            self.conn.commit()
            log_event(f"User signed up - username:{username}")
            return True, "Signup successful!"
        except sqlite3.IntegrityError:
            log_event(f"Username is not available - username:{username}")
            return False, "Username already taken!"

    def signin(self, username, password):
        """
        Returns (True, message) on success
        Returns (False, message) on failure
        """
        hashed = self.hasher(password)
        self.cursor.execute(
            "SELECT password FROM users WHERE username = ?",
            (username,)
        )
        result = self.cursor.fetchone()

        if result and result[0] == hashed:
            log_event(f"Login successful - username: {username}")
            return True, f"Welcome, {username}!"
        log_event(f"Login failed - wrong credentials - username: {username}")
        return False, "Invalid username or password!"

    def close(self):
        """Close database connection"""
        self.conn.close()
        