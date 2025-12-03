from django.shortcuts import redirect
from django.conf import settings
from django.urls import reverse
import re


class LoginRequiredMiddleware:
    """Require login for all views except a small whitelist.

    Exemptions include: login/logout/password reset/admin/static/media and any
    URLs configured in `LOGIN_EXEMPT_URLS` (optional setting).
    """
    def __init__(self, get_response):
        self.get_response = get_response
        # Build a list of regex patterns to exempt
        exempt = getattr(settings, 'LOGIN_EXEMPT_URLS', [])
        # Always allow these by default
        default_exempt = [
            r'^/login/?$',
            r'^/logout/?$',
            r'^/password_reset/?$',
            r'^/password_reset/done/?$',
            r'^/reset/.+',
            r'^/reset/done/?$',
            r'^/admin/.*$',
            r'^/static/.*$',
            r'^/media/.*$',
            r'^/$'
        ]
        self.exempt_urls = [re.compile(x) for x in (default_exempt + list(exempt))]

    def __call__(self, request):
        # If user is authenticated, allow
        if request.user.is_authenticated:
            return self.get_response(request)

        path = request.path
        # Allow if path matches any exempt pattern
        for pattern in self.exempt_urls:
            if pattern.match(path):
                return self.get_response(request)

        # Otherwise redirect to login page
        login_url = settings.LOGIN_URL if settings.LOGIN_URL else '/login/'
        return redirect(f"{login_url}?next={request.path}")
