from django.conf import settings

PROTOCOL_NAME = getattr(settings, 'HYPERLINKS_PROTOCOL', 'djangolink')
LINK_CLASS_PATHS = getattr(settings, 'HYPERLINKS_CLASSES', ())
USE_MODELS = getattr(settings, 'HYPERLINKS_USE_MODELS', False)

