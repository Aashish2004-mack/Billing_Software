import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from make import app
    print("Starting Billing Software...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    app.run(debug=True, host='127.0.0.1', port=5000)
except Exception as e:
    print(f"Error starting application: {e}")
    input("Press Enter to exit...")