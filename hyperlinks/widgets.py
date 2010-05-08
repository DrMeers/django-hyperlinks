from django import forms
from django.utils.safestring import mark_safe
from django.core.urlresolvers import reverse

class TinyMCEEditor(forms.Textarea):

    # class Media:
    #     js = (
    #         'js/jquery.js',
    #         'js/tiny_mce/tiny_mce.js',
    #         'js/tiny_mce/init.js',            
    #     )
    # put this in your ModelAdmin class instead?
    
    def render(self, name, value, attrs=None):
        rendered = super(TinyMCEEditor, self).render(name, value, attrs)
        return rendered + mark_safe(u'''
            <script type="text/javascript" src="%s"></script>
            <script type="text/javascript">
                tinyMCE.execCommand('mceAddControl', true, 'id_%s');
            </script>''' % (reverse('django_hyperlinks_tinymce.js'), name))
