from django.conf.urls.defaults import *

urlpatterns = patterns('hyperlinks.views',
    (r'^$', 'choose_class'), 
    (r'^(\w+)/$', 'get_form'),
    (r'^new/(\w+)/$', 'get_form', {'new': True}),
    url(r'^new/$', 'get_form', name='new_hyperlink_base_url'),  
    (r'', 'choose_class'), #django.views.generic.simple.redirect_to?
    )
