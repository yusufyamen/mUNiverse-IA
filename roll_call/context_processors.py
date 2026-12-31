
from django.contrib.auth import get_user_model                


def roll_call_flags(request):
    user = request.user
    is_secgen = False
    show_rollcall = False
    if user.is_authenticated:
        try:
            in_sec_group = user.groups.filter(name__in=['Secretary Generals']).exists()
            in_chair_group = user.groups.filter(name__in=['Chairs']).exists()
        except Exception:
            in_sec_group = False
            in_chair_group = False
        profile = getattr(user, 'profile', None)
        is_secgen = user.is_superuser or in_sec_group or (profile and profile.role == 'secretary_general')
        show_rollcall = user.is_superuser or in_sec_group or in_chair_group or (profile and profile.role in ['secretary_general', 'chair'])

    is_chair = False
    if user.is_authenticated:
        try:
            in_chair_group = user.groups.filter(name__in=['Chairs']).exists()
        except Exception:
            in_chair_group = False
        profile = getattr(user, 'profile', None)
        is_chair = in_chair_group or (profile and profile.role == 'chair')

    return {
        'is_secgen': is_secgen,
        'show_rollcall': show_rollcall,
        'is_chair': is_chair,
    }
