#!/usr/bin/env python
import os
import django
from pathlib import Path

# Setup Django
BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.db import connection

print('=== YOUR SQLITE TABLES ===')
cursor = connection.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()

for table in tables:
    table_name = table[0]
    print(f'\nTable: {table_name}')

    # Get row count
    try:
        cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cursor.fetchone()[0]
        print(f'  Rows: {count}')

        # Show structure for blog tables
        if table_name.startswith('blog_'):
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            print('  Columns:')
            for col in columns:
                print(f'    - {col[1]} ({col[2]})')
    except:
        print('  (System table)')

print('\n=== SUMMARY ===')
print('Your db.sqlite3 file contains all Django tables and your blog data!')
print('Use Django ORM or a database browser to view/edit the data.')