from hyperlinks.utils import render_links

class HyperlinksMiddleware:
    def process_response(self, request, response):
        response.content = render_links(response.content)
        return response
               
