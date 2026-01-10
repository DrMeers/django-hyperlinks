from django.conf import settings

from .utils import render_links


class HyperlinksMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if response.status_code == 200:
            content_type = response.get('Content-Type', '')
            if 'html' in content_type:
                try:
                    response.content = render_links(response.content).encode('utf-8')
                except Exception:
                    if settings.DEBUG:
                        raise
                    # fail silently in production

        return response
