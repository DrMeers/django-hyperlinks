from hyperlinks.utils import render_links
from django.conf import settings

class HyperlinksMiddleware:
    def process_response(self, request, response):
        try:
            response.content = render_links(response.content)
        except:
            if settings.DEBUG:
                raise
            else:
                pass # fail silently in production!
        return response
               
