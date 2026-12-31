

from django import template  

register = template.Library()

@register.filter
def delegation_name(user, committee):
    
    if not user or not committee:
        return str(user) if user else "Unknown"
    
    from roll_call.models import Delegation
    delegation = Delegation.objects.filter(
        committee=committee,
        members=user
    ).first()
    
    return delegation.name if delegation else str(user)


@register.filter
def get_item(mapping, key):
    
    if not mapping:
        return None
    try:
        val = mapping.get(key)
        if val is not None:
            return val
        try:
            ik = int(key)
        except Exception:
            return None
        return mapping.get(ik)
    except Exception:
        return None
