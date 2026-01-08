"""
JWT Utility functions for token generation and decoding
Production-level JWT handling
"""
import jwt
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from datetime import datetime
import json


def get_tokens_for_user(user):
    """
    Generate access and refresh tokens for a user
    Returns: dict with 'access' and 'refresh' tokens
    """
    refresh = RefreshToken.for_user(user)
    
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


def decode_jwt_token(token):
    """
    Decode JWT token and return header, payload, and signature
    Returns: dict with 'header', 'payload', 'signature', and 'full_token'
    """
    try:
        # Decode without verification first to get header and payload
        decoded = jwt.decode(token, options={"verify_signature": False})
        
        # Get the raw token parts
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        header_part = parts[0]
        payload_part = parts[1]
        signature_part = parts[2]
        
        # Decode base64url encoded parts
        import base64
        import binascii
        
        def base64url_decode(data):
            # Add padding if needed
            padding = 4 - len(data) % 4
            if padding != 4:
                data += '=' * padding
            return base64.urlsafe_b64decode(data)
        
        try:
            header_json = base64url_decode(header_part)
            payload_json = base64url_decode(payload_part)
            
            header = json.loads(header_json)
            payload = json.loads(payload_json)
        except:
            header = {}
            payload = {}
        
        return {
            'header': header,
            'payload': payload,
            'signature': signature_part,
            'full_token': token,
            'header_encoded': header_part,
            'payload_encoded': payload_part,
        }
    except Exception as e:
        return None


def verify_token(token):
    """
    Verify if a token is valid
    Returns: True if valid, False otherwise
    """
    try:
        jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        return True
    except:
        return False

