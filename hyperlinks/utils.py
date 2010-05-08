from hyperlinks.settings import PROTOCOL_NAME, LINK_CLASS_PATHS
from hyperlinks.forms import Hyperlink
from django.http import QueryDict
from django.core.exceptions import ImproperlyConfigured
from django.utils.importlib import import_module
from django.conf import settings
import re

pattern = re.compile(r'<a href="%s://(\w+)/\??([^"]*)">([^<]*)</a>' % \
                         PROTOCOL_NAME)

class NoSuchLinkClass(Exception):
    """ Class with requested name does not exist in HYPERLINK_CLASSES """
    pass

def get_link_classes():
    class_list = []
    for path in LINK_CLASS_PATHS:
        i = path.rfind('.')
        module, class_name = path[:i], path[i+1:]
        try:
            mod = import_module(module)
        except ImportError, e:
            raise ImproperlyConfigured(
                'Error importing HYPERLINK_CLASSES module %s: "%s"' %
                (module, e))
        try:
            cls = getattr(mod, class_name)
        except AttributeError:
            raise ImproperlyConfigured(
                'Module "%s" does not define a "%s" Hyperlink class' % 
                (module, class_name))
        class_list.append(cls)
    return tuple(class_list)

def get_link_class(class_name):
    for cls in get_link_classes():
        if cls.__name__ == class_name:
            return cls
    raise NoSuchLinkClass, class_name

def _render_link(match):
    class_name, query_string, inner_html = match.groups()
    try:
        cls = get_link_class(class_name)
        link = cls(QueryDict(query_string))
        return link.render(inner_html)
    except: # NoSuchLinkClass, or perhaps invalid form assertion, etc.
        if settings.DEBUG:
            raise
        else:
            return match.group() # fail silently

def render_links(string):
    return pattern.sub(_render_link, string)
               
