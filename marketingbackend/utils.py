from functools import wraps
from typing import get_type_hints
from rest_framework.request import Request
from rest_framework.response import Response

def with_query_params(from_query_params: bool = True, from_json_payload: bool = False, from_headers: bool = False):
    def decorator(func):
        @wraps(func)
        def wrapper(self, request: Request, *args, **kwargs):
            hints = get_type_hints(func)
            print(hints)
            params = {}
            if from_query_params:
                params = request.query_params.dict()
            if from_json_payload:
                params = request.data
            if from_headers:
                params = request.headers

            for param, type_of_param in hints.items():
                if param in ['request', "self", "user"]:
                    continue
                try:
                    value_of_param = params.get(param)
                    if type_of_param(value_of_param):
                        kwargs[param] = type_of_param(value_of_param)
                except:
                    return Response(exception=True, status=400)
            return func(self, request, *args, **kwargs)
        return wrapper
    return decorator
