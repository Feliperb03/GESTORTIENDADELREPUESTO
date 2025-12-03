from django.contrib.auth.decorators import user_passes_test


def group_required(group_names):
    """Decorator factory: require that the user is authenticated and belongs to one of the groups.

    Accepts a single group name or an iterable of group names.
    """
    if isinstance(group_names, str):
        group_list = [group_names]
    else:
        group_list = list(group_names)

    def in_groups(user):
        if not user or not user.is_authenticated:
            return False
        if user.is_superuser:
            return True
        return user.groups.filter(name__in=group_list).exists()

    return user_passes_test(in_groups, login_url='login')
