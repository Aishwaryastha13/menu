from django.urls import path
from menu.core.api.v1.views import test_error, test_html_email

urlpatterns = [
    path("test-error/", test_error, name="test-error"),
    path("test-html-email/", test_html_email.as_view(), name="test-html-email"),
]