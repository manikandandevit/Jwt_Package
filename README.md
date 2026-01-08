# Django JWT Authentication System

A production-level Django authentication system using JWT (JSON Web Tokens) with login, register, and welcome pages.

## Features

- ✅ User Registration with validation
- ✅ Secure Login with JWT token generation
- ✅ Welcome page displaying JWT token details:
  - Header (algorithm, token type)
  - Payload (user claims, expiration)
  - Signature (cryptographic seal)
  - Full Access Token
  - Full Refresh Token
- ✅ Production-level security configurations
- ✅ Beautiful, modern UI design
- ✅ Token rotation and blacklisting support

## Installation

1. **Create a virtual environment:**
```bash
python -m venv venv
```

2. **Activate virtual environment:**
   - Windows:
   ```bash
   venv\Scripts\activate
   ```
   - Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run migrations:**
```bash
python manage.py migrate
```

5. **Create a superuser (optional):**
```bash
python manage.py createsuperuser
```

6. **Run the development server:**
```bash
python manage.py runserver
```

7. **Access the application:**
   - Register: http://127.0.0.1:8000/register/
   - Login: http://127.0.0.1:8000/login/
   - Welcome: http://127.0.0.1:8000/welcome/ (after login)

## Project Structure

```
.
├── authentication/          # Authentication app
│   ├── __init__.py
│   ├── apps.py
│   ├── views.py             # Login, Register, Welcome views
│   ├── urls.py              # URL routing
│   ├── jwt_utils.py         # JWT token utilities
│   └── templatetags/        # Custom template filters
│       ├── __init__.py
│       └── json_filter.py
├── jwt_project/             # Main project settings
│   ├── __init__.py
│   ├── settings.py          # Django settings with JWT config
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── templates/                # HTML templates
│   ├── base.html
│   └── authentication/
│       ├── register.html
│       ├── login.html
│       └── welcome.html
├── manage.py
├── requirements.txt
└── README.md
```

## JWT Configuration

The system uses `djangorestframework-simplejwt` with the following production-level settings:

- **Access Token Lifetime:** 15 minutes
- **Refresh Token Lifetime:** 7 days
- **Algorithm:** HS256
- **Token Rotation:** Enabled
- **Blacklist After Rotation:** Enabled

## Security Features

- Password validation (minimum 8 characters)
- CSRF protection
- Secure session cookies
- XSS protection
- Content type sniffing protection
- Token-based authentication

## Usage

1. **Register a new user:**
   - Navigate to `/register/`
   - Fill in username, email, and password
   - Submit the form

2. **Login:**
   - Navigate to `/login/`
   - Enter your credentials
   - Upon successful login, you'll be redirected to the welcome page

3. **View JWT Details:**
   - After login, the welcome page displays:
     - Decoded header and payload for both access and refresh tokens
     - Token signatures
     - Full token strings
     - Token metadata (lifetime, algorithm)

## Production Deployment Notes

Before deploying to production:

1. Change `SECRET_KEY` in `settings.py` to a secure random value
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` properly
4. Set `SESSION_COOKIE_SECURE = True` (requires HTTPS)
5. Set `CSRF_COOKIE_SECURE = True` (requires HTTPS)
6. Use environment variables for sensitive settings
7. Use a production database (PostgreSQL recommended)
8. Set up proper logging
9. Configure static files serving
10. Use HTTPS in production

## Technologies Used

- Django 4.2.7
- Django REST Framework
- djangorestframework-simplejwt
- PyJWT
- Python 3.8+

## License

This project is for educational purposes.

