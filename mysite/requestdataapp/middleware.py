import time
from django.http import HttpResponseForbidden


class SimpleThrottlingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.last_requests = {}

    def __call__(self, request):
        ip = request.META.get('REMOTE_ADDR')
        now = time.time()

        if ip in self.last_requests:
            if now - self.last_requests[ip] < 2:  # Лимит 2 секунды
                return HttpResponseForbidden("Ошибка 403: Слишком много запросов. Подождите.")

        self.last_requests[ip] = now
        return self.get_response(request)
