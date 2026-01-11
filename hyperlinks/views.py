from django.contrib.admin.views.decorators import staff_member_required
from django.http import Http404
from django.shortcuts import render

from .forms import Hyperlink
from .settings import PROTOCOL_NAME
from .utils import get_link_class, get_link_classes, NoSuchLinkClass

LINK_CLASSES = get_link_classes()


@staff_member_required
def choose_class(request):
    return render(request, 'hyperlinks/popup_choice.html', {
        'PROTOCOL_NAME': PROTOCOL_NAME,
        'subclasses': LINK_CLASSES,
        'redirected': '_redirected' in request.GET,
    })


@staff_member_required
def get_form(request, class_name=None, **kwargs):
    try:
        form = get_link_class(class_name)
    except NoSuchLinkClass:
        raise Http404(f"No such link class: {class_name}")

    context = {}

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
                return render(request, 'hyperlinks/popup_save.html', context)
    else:
        if request.GET:
            form = form(request.GET)
        else:
            form = form()
            if kwargs.pop('new', False):
                form.initial['dynamic_content'] = True

    context.update({'form': form, 'subclasses': LINK_CLASSES})
    return render(request, 'hyperlinks/popup_form.html', context)
