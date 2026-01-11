from django import forms
from django.urls import reverse
from django.utils.safestring import mark_safe


class TinyMCEEditor(forms.Textarea):

    def render(self, name, value, attrs=None):
        rendered = super().render(name, value, attrs)
        return rendered + mark_safe(f'''
            <script type="text/javascript" src="{reverse('hyperlinks:django_hyperlinks_tinymce.js')}"></script>
            <script type="text/javascript">
                tinyMCE.execCommand('mceAddControl', true, 'id_{name}');
            </script>''')
