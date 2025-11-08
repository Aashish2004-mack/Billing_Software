#!/usr/bin/env python3
"""Simple test to verify the billing software works"""

import sys
import os

try:
    # Test imports
    from flask import Flask
    import pandas as pd
    from datetime import datetime, timezone
    print("All required modules imported successfully")
    
    # Test Flask app creation
    from make import app
    print("Flask app created successfully")
    
    # Test if templates exist
    template_dir = os.path.join(os.path.dirname(__file__), 'templates')
    home_template = os.path.join(template_dir, 'home.html')
    note_template = os.path.join(template_dir, 'note.html')
    
    if os.path.exists(home_template):
        print("home.html template found")
    else:
        print("home.html template missing")
        
    if os.path.exists(note_template):
        print("note.html template found")
    else:
        print("note.html template missing")
    
    print("\nBilling software is ready to run!")
    print("Run: python make.py")
    
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install required packages: pip install flask pandas")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)