from django import forms
from django.utils.safestring import mark_safe

class TinyMCEEditor(forms.Textarea):

    class Media:
        js = (
            'js/jquery.js',
            'js/tiny_mce/tiny_mce.js',
            'js/tiny_mce/standard_init.js',
        )

    def render(self, name, value, attrs=None):
        rendered = super(TinyMCEEditor, self).render(name, value, attrs)
        return rendered + mark_safe(u'''
            <script type="text/javascript">
                tinyMCE.execCommand('mceAddControl', true, 'id_%s');
            </script>''' % name)
