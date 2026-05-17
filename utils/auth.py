# utils/auth.py
import csv
import os
import hashlib
import pandas as pd
from pathlib import Path

FILE = "users.csv"
HEADERS = ["name", "email", "password"]

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.strip().encode()).hexdigest()

def create_csv():
    """Create users.csv if it doesn't exist with correct headers"""
    if not os.path.exists(FILE):
        with open(FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
        print(f"Created new {FILE} with headers: {HEADERS}")

def fix_existing_csv():
    """Fix existing CSV if it has incorrect headers"""
    if os.path.exists(FILE):
        with open(FILE, 'r', encoding='utf-8') as f:
            first_line = f.readline().strip()
        
        # Check if headers are correct
        if first_line != ",".join(HEADERS):
            print(f"Fixing existing {FILE}...")
            # Read existing data
            df = pd.read_csv(FILE)
            
            # Check if first column might be name
            if len(df.columns) >= 1:
                # Rename first column to 'name' if it's not already
                if df.columns[0] != 'name':
                    df.rename(columns={df.columns[0]: 'name'}, inplace=True)
            
            # Ensure all required columns exist
            for col in HEADERS:
                if col not in df.columns:
                    df[col] = None
            
            # Reorder columns
            df = df[HEADERS]
            
            # Save with correct headers
            df.to_csv(FILE, index=False)
            print(f"Fixed {FILE} with correct headers")

def register_user(name, email, password):
    """Register a new user"""
    create_csv()
    fix_existing_csv()  # Fix any existing CSV issues
    
    name = name.strip()
    email = email.strip().lower()
    hashed_password = hash_password(password)
    
    # Check if user already exists
    try:
        df = pd.read_csv(FILE)
        
        # Check if email already exists
        if email in df['email'].values:
            print(f"Registration failed: Email {email} already exists")
            return False
        
        # Add new user
        new_user = pd.DataFrame([[name, email, hashed_password]], columns=HEADERS)
        df = pd.concat([df, new_user], ignore_index=True)
        df.to_csv(FILE, index=False)
        
        print(f"User registered successfully: {name} ({email})")
        return True
        
    except Exception as e:
        print(f"Error in register_user: {e}")
        return False

def login_user(email, password):
    """Login user and return name if successful"""
    create_csv()
    fix_existing_csv()  # Fix any existing CSV issues
    
    email = email.strip().lower()
    hashed_password = hash_password(password)
    
    try:
        df = pd.read_csv(FILE)
        
        # Debug prints (remove in production)
        print(f"Looking for email: {email}")
        print(f"Available emails: {df['email'].tolist()}")
        print(f"Provided password hash: {hashed_password}")
        
        # Find user
        user = df[(df['email'] == email) & (df['password'] == hashed_password)]
        
        if not user.empty:
            user_name = user.iloc[0]['name']
            print(f"Login successful: {user_name}")
            return user_name
        else:
            # Check if email exists but password is wrong
            if email in df['email'].values:
                print("Password mismatch")
            else:
                print("Email not found")
            return False
            
    except Exception as e:
        print(f"Error in login_user: {e}")
        return False

def list_all_users():
    """Helper function to debug - lists all users"""
    create_csv()
    try:
        df = pd.read_csv(FILE)
        print("\n=== All Users ===")
        for _, row in df.iterrows():
            print(f"Name: {row['name']}, Email: {row['email']}, Password Hash: {row['password'][:20]}...")
        print("================\n")
        return df
    except Exception as e:
        print(f"Error listing users: {e}")
        return None

def delete_user(email):
    """Helper function to delete a user (for testing)"""
    try:
        df = pd.read_csv(FILE)
        df = df[df['email'] != email.strip().lower()]
        df.to_csv(FILE, index=False)
        print(f"Deleted user with email: {email}")
        return True
    except Exception as e:
        print(f"Error deleting user: {e}")
        return False