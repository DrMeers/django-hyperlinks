from django.urls import path, re_path
from django.views.generic import TemplateView

from . import views

app_name = 'hyperlinks'

urlpatterns = [
    path('', views.choose_class, name='choose_class'),
    re_path(r'^(?P<class_name>\w+)/$', views.get_form, name='get_form'),
    re_path(r'^new/(?P<class_name>\w+)/$', views.get_form, {'new': True}, name='get_form_new'),
    path('new/', views.get_form, name='new_hyperlink_base_url'),
    path(
        'django_hyperlinks_tinymce.js',
        TemplateView.as_view(
            template_name='hyperlinks/django_hyperlinks.js',
            content_type='application/javascript'
        ),
        name='django_hyperlinks_tinymce.js'
    ),
]
