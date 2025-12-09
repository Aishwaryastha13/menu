from rest_framework.exceptions import APIException
from rest_framework import status


class NotFoundException(APIException):
    status_code = status.HTTP_204_NO_CONTENT
    default_detail = "No related data found."
    default_code = "no_content"