from hyperlinks.forms import Hyperlink
from hyperlinks.settings import PROTOCOL_NAME
from hyperlinks.utils import get_link_class, get_link_classes
from django.http import HttpResponse
from django.shortcuts import render_to_response
from django.conf import settings
from django.template import RequestContext
import os

# todo: fix harcoded js/tiny_mce
TINYMCE_JS_ROOT = os.path.join(settings.MEDIA_URL, 'js/tiny_mce/')

LINK_CLASSES = get_link_classes()

def choose_class(request):
    return render_to_response(
        'hyperlinks/popup_choice.html',
        RequestContext(request, {
                'PROTOCOL_NAME': PROTOCOL_NAME,
                'TINYMCE_JS_ROOT': TINYMCE_JS_ROOT,
                'subclasses': LINK_CLASSES,
                'redirected': '_redirected' in request.GET,
            }))

def get_form(request, class_name, **kwargs):
    form = get_link_class(class_name)

    context = RequestContext(request, {'TINYMCE_JS_ROOT': TINYMCE_JS_ROOT})

    if request.method == 'POST':
        form = form(request.POST)
        if form.is_valid():
            url = form.get_URL()
            if url:
                if form.cleaned_data['dynamic_content']:
                    dynamic_content = form.get_dynamic_content()
                else:
                    dynamic_content = ''
                context.update(
                    {'url': url, 'dynamic_content': dynamic_content})
                return render_to_response(
                    'hyperlinks/popup_save.html', context)
    else:
        if request.GET:
            form = form(request.GET)
        else:
            form = form()
            if kwargs.pop('new',False):
                form.initial['dynamic_content'] = True

    context.update({'form': form, 'subclasses': LINK_CLASSES})
    return render_to_response('hyperlinks/popup_form.html', context)

