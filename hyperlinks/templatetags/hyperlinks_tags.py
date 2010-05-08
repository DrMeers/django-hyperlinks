from django import template
register = template.Library()
from hyperlinks.utils import get_link_classes

class HyperlinkClassesNode(template.Node):
    def __init__(self, var_name):
        print "__init__", var_name
        self.var_name = var_name
    def render(self, context):
        context[self.var_name] = get_link_classes()
        return ''

@register.tag
def get_hyperlink_classes(parser, token):
    try:
        tag_name, _as, var_name = token.contents.split(None, 2)
        assert _as == 'as'
    except:
        raise template.TemplateSyntaxError, (
            "USAGE: %r as <var_name>" % token.contents.split()[0])
    return HyperlinkClassesNode(var_name)
