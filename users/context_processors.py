

def user_role_checks(request):
    if not request.user.is_authenticated:
        return {
            'is_admin': False,
            'is_secgen': False,
            'is_chair': False,
            'is_delegate': False,
        }

    user = request.user
    return {
        'is_admin': user.groups.filter(name='Admins').exists(),
        'is_secgen': user.groups.filter(name='Secretary Generals').exists(),
        'is_chair': user.groups.filter(name='Chairs').exists(),
        'is_delegate': user.groups.filter(name='Delegates').exists(),
    }
