from hyperlinks.utils import render_links
from django.conf import settings

class HyperlinksMiddleware:
    def process_response(self, request, response):
        if response.status_code == 200:
            if response['Content-Type'].count('html'):
                try:
                    decoded_content = response.content.decode('utf-8')
                except UnicodeDecodeError:
                    decoded_content = response.content
                try:
                    response.content = \
                        render_links(response.content).encode('utf-8')
                except:
                    if settings.DEBUG:
                        raise
                    else:
                        pass # fail silently in production!
        return response
               
