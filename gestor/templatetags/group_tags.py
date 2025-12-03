from django import template

register = template.Library()


@register.filter(name='has_group')
def has_group(user, group_name):
    """Return True if the user is in the given group name or is superuser."""
    try:
        if not user or not user.is_authenticated:
            return False
        if user.is_superuser:
            return True
        return user.groups.filter(name=group_name).exists()
    except Exception:
        return False
