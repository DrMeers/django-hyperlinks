from django.contrib import admin

try:
    from hyperlinks.models import ExternalLink
    admin.site.register(ExternalLink)
except:
    pass # USE_MODELS probably == False

