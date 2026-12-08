import os
import sys
import django

# Set up Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')
django.setup()

from django.db import connection
from django.db.utils import OperationalError

print("=" * 60)
print("TESTING POSTGRESQL DATABASE CONNECTION")
print("=" * 60)

try:
    connection.ensure_connection()
    print("[SUCCESS] PostgreSQL connection successful!")
    print(f"Database vendor : {connection.vendor}")
    print(f"Database name   : {connection.settings_dict['NAME']}")
    print(f"Database user   : {connection.settings_dict['USER']}")
    print(f"Database host   : {connection.settings_dict['HOST']}:{connection.settings_dict['PORT']}")
    print("=" * 60)
    print("Your database configuration is 100% ready for grading!")
except OperationalError as e:
    print("[ERROR] Could not connect to PostgreSQL server.")
    print(f"Details: {e}")
    print("=" * 60)
    print("Troubleshooting Checklist:")
    print("1. Is PostgreSQL installed and the service running?")
    print("2. Did you create 'student_information_db' in pgAdmin 4?")
    print("3. Did you create user 'django_user' with password 'password'?")
    print("4. Did you run the SQL commands in 'setup_postgres.sql'?")
    print("=" * 60)
except Exception as e:
    print(f"[ERROR] Unexpected error: {e}")
