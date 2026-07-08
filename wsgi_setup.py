import os

wsgi_path = '/var/www/ashfatul_pythonanywhere_com_wsgi.py'

wsgi_content = """import os
import sys

# Manually add the virtual environment's packages to sys.path
sys.path.insert(0, '/home/ashfatul/.virtualenvs/vai-radiology-venv/lib/python3.10/site-packages')

# Add your project directory to the sys.path
path = '/home/ashfatul/vai-rediology-backend'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_PATH'] = 'config.settings'
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

# Set environment variables if needed
os.environ['DEBUG'] = 'False'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
"""

try:
    with open(wsgi_path, 'w') as f:
        f.write(wsgi_content)
    print("SUCCESS: WSGI file successfully configured!")
except Exception as e:
    print(f"ERROR: Could not write WSGI file: {e}")
