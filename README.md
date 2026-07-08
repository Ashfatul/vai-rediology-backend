# VAi Radiology Backend

Django-based API providing REST interfaces for secure login/registration, daily Kanban task schedules, and custom polygon coordinate overlays mapping to uploaded scan images.

## Technical Details

- **Python Version:** `3.12.3`
- **Django Version:** `6.0.6`

### Setup and Running Instructions

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install django djangorestframework django-cors-headers pillow django-extensions
   ```
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Seed a default superuser:
   ```bash
   echo "from django.contrib.auth.models import User; User.objects.filter(email='demo@example.com').delete(); User.objects.create_superuser('demo', 'demo@example.com', 'password123')" | python manage.py shell
   ```
6. Start the server:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```
   *The API will run at `http://localhost:8000`.*

### Database Seeding & Mock Data
To wipe the database and seed it with demo tasks (scheduled for today) and images with pre-drawn colored annotations for testing:
```bash
python manage.py seed_db
```
The demo data and seed logic resides in:
* **Seed Script Location**: [seed_db.py](file:///mnt/01DAAF995C961E10/personal_projects/Job%20Assignments/VAi%20Radiology/backend/tasks/management/commands/seed_db.py)

---

## The Villains Face & Defeated (Developer Saga)

### 👾 Villain 1: Django built-in Username Constraint vs Email Login
* **The Villain:** The requirement asked for a simple login page using Email and Password. However, Django's default User model relies on a unique `username` string constraint.
* **The Victory:** Overcame the issue elegantly inside the `login_view` without needing a complex custom User subclass. The view dynamically parses the input email (replacing special symbols like `@` and `.` with safe underscores `_`) to resolve a valid unique `username` constraint while creating users on the fly during registration.

### 👾 Villain 2: CORS Pre-flight Blockades
* **The Villain:** Browsers blocked Axios/Fetch requests from our Next.js frontend (origin `http://localhost:3000`) due to cross-origin headers not matching the Django application's origin headers.
* **The Victory:** Defeated by configuring CORS headers using the `django-cors-headers` package, updating Django's middleware pipeline (`CorsMiddleware` at the absolute top), and setting `CORS_ALLOW_ALL_ORIGINS = True` for smooth API synchronization.
