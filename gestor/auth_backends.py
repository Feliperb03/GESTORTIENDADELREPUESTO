from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

UserModel = get_user_model()


class EmailOrUsernameModelBackend(ModelBackend):
    """Authentication backend that allows users to authenticate using either
    their username or their email address (case-insensitive for email).

    It defers to the standard ModelBackend for permissions and other checks.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get('email') or kwargs.get(UserModel.USERNAME_FIELD)

        user = None
        # Try to fetch by username first
        try:
            user = UserModel.objects.get(username=username)
        except UserModel.DoesNotExist:
            # Fall back to email (case-insensitive)
            try:
                user = UserModel.objects.get(email__iexact=username)
            except UserModel.DoesNotExist:
                return None

        if user and user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
