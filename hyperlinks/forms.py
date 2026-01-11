from django import forms
from django.utils.http import urlencode
from django.http import QueryDict
from django.template import loader
from hyperlinks.settings import PROTOCOL_NAME
import re

class Hyperlink(forms.Form):
    """ A 'form' which contains all necessary parameters for a 'link' 

    The name of the subclass is used as its 'key' in djangolink:// urls,
    so should be chosen carefully and changed only if you know what you are 
    doing!

    Can be instantiated with a query string using django.http.QueryDict:
        Hyperlink(QueryDict('user=2&xyz=test'))

    """

    template = 'hyperlinks/link.html'

    @classmethod
    def get_name(cls):
        if hasattr(cls, 'name'):
            return cls.name
        else:
            return cls.__name__

    @classmethod
    def class_name(cls):
        """ For use in templates """
        return cls.__name__

    dynamic_content = forms.BooleanField(
        initial=False, required=False,
        help_text=("Replace contents of link with textual representation "
                   "of linked object"))

    def get_dynamic_content(self):
        """ By default returns string representation of first ModelChoiceField,
        or class name if there is none. Can be overridden in subclasses. 
        Should be called after validation.
        """
        field = self.get_first_model_choice_field()
        if not field:
            # fall back to class name
            return self.__class__.__name__
        else:
            return str(self.cleaned_data[field])

    def get_first_model_choice_field(self):
        for field in self.fields:
            if isinstance(self.fields[field], forms.ModelChoiceField):
                return field
        return None

    def get_query_string(self):
        assert self.is_valid(), 'Invalid form!'
        # use raw data so we get ids, etc instead of objects
        # remove extraneous parameters from data
        params = dict([(key, value) for (key, value) in self.data.items()
                       if key in self.fields])
        return urlencode(params)

    def get_URL(self):
        return '%s://%s/?%s' % (
            PROTOCOL_NAME,
            self.__class__.__name__, 
            self.get_query_string()
            )

    def render_link(self, inner_html=''):
        """Render the hyperlink HTML. Named render_link to avoid conflict with Django 4.x form.render()"""
        assert self.is_valid(), 'Invalid form!'
        context = self.cleaned_data.copy()
        context['inner_html'] = inner_html
        if context['dynamic_content']:
            context['dynamic_content'] = self.get_dynamic_content()
        # create generic shortcut to first model choice field for use in 
        # template:
        model_choice_field = self.get_first_model_choice_field()
        if model_choice_field:
            context['model_instance'] = context[model_choice_field]
        context['form'] = self
        return loader.render_to_string(self.template, context).strip()

    @staticmethod
    def from_URL(URL):
        match = re.match(r'^(\w+)://(\w+)/\??(.*)$', URL)
        assert match, 'Invalid URL format'
        assert match.groups()[0] == PROTOCOL_NAME, \
            'Hyperlink protocol must be "%s"' % PROTOCOL_NAME
        for subclass in Hyperlink.__subclasses__():
            if subclass.__name__ == match.groups()[1]:
                return subclass(QueryDict(match.groups()[2]))
        raise Exception(f'No such Hyperlink subclass ({match.groups()[1]})')


