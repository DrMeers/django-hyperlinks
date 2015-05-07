try:
    from django.conf.urls.defaults import patterns, url
except ImportError:
    from django.conf.urls import patterns, url
try:
    from django.views.generic.simple import direct_to_template
except ImportError:
    from django.shortcuts import render
    def direct_to_template(request, *args, **kwargs):
        kwargs['template_name'] = kwargs.pop('template')
        return render(*args, **kwargs)

urlpatterns = patterns(
    'hyperlinks.views',
    (r'^$', 'choose_class'), 
    (r'^(\w+)/$', 'get_form'),
    (r'^new/(\w+)/$', 'get_form', {'new': True}),
    url(r'^new/$', 'get_form', name='new_hyperlink_base_url'),
    url(r'^django_hyperlinks_tinymce.js$',
        direct_to_template,
        {'template': 'hyperlinks/django_hyperlinks.js'},
        name='django_hyperlinks_tinymce.js'),
    (r'', 'choose_class'), #django.views.generic.simple.redirect_to?
    )
