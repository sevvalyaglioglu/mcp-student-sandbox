AWS_SECRET_KEY = "AKIA_FAKE_KEY_123456789_STUDENT_TEST"
def connect():
    print(f"Connecting with: {AWS_SECRET_KEY}")
import os

# Load AWS_SECRET_KEY from environment variables
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY", "")

def connect():
    if not AWS_SECRET_KEY:
        raise ValueError("AWS_SECRET_KEY is not set in environment variables.")
    print("Connecting with AWS_SECRET_KEY")