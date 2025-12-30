# main.py

import os
import sys

def main():
    try:
        # Run the login screen as the starting point
        os.system("python app/login.py")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
