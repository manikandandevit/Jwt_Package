"""
Authentication views for login, register, and welcome page
Production-level authentication with JWT
"""
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from .jwt_utils import get_tokens_for_user, decode_jwt_token


@require_http_methods(["GET", "POST"])
def register_view(request):
    """
    User registration view
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return render(request, 'authentication/register.html')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'authentication/register.html')
        
        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'authentication/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'authentication/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'authentication/register.html')
        
        # Create user
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
            return render(request, 'authentication/register.html')
    
    return render(request, 'authentication/register.html')


@require_http_methods(["GET", "POST"])
def login_view(request):
    """
    User login view with JWT token generation
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Username and password are required.')
            return render(request, 'authentication/login.html')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Login user (creates session)
            login(request, user)
            
            # Generate JWT tokens
            tokens = get_tokens_for_user(user)
            
            # Store tokens in session for welcome page
            request.session['access_token'] = tokens['access']
            request.session['refresh_token'] = tokens['refresh']
            
            return redirect('welcome')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'authentication/login.html')
    
    return render(request, 'authentication/login.html')


@login_required
def welcome_view(request):
    """
    Welcome page displaying JWT token details
    """
    access_token = request.session.get('access_token')
    refresh_token = request.session.get('refresh_token')
    
    if not access_token or not refresh_token:
        messages.error(request, 'No tokens found. Please login again.')
        return redirect('login')
    
    # Decode tokens
    access_token_data = decode_jwt_token(access_token)
    refresh_token_data = decode_jwt_token(refresh_token)
    
    context = {
        'user': request.user,
        'access_token': access_token,
        'refresh_token': refresh_token,
        'access_token_data': access_token_data,
        'refresh_token_data': refresh_token_data,
    }
    
    return render(request, 'authentication/welcome.html', context)


def logout_view(request):
    """
    Logout view - clears session and tokens
    """
    request.session.flush()
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

