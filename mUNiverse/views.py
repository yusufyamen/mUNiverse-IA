from django.views.decorators.csrf import requires_csrf_token
from django.template import loader
from django.http import HttpResponseForbidden

@requires_csrf_token
def csrf_failure(request, reason=""):
    context = {
        'csrf_cookie': request.COOKIES.get('csrftoken'),
        'csrf_token_post': request.POST.get('csrfmiddlewaretoken'),
        'csrf_token_form': request.POST.get('csrfmiddlewaretoken'),
        'request_method': request.method,
        'referer': request.META.get('HTTP_REFERER'),
        'origin': request.META.get('HTTP_ORIGIN'),
        'path': request.path,
        'reason': reason,
    }
    template = loader.get_template('404_csrf_debug.html')
    return HttpResponseForbidden(template.render(context, request))
from django.shortcuts import render               

def home_page(request):
    return render(request, 'home.html')