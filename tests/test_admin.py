from django.contrib.admin.sites import AdminSite
from django.db import models
from django.test import SimpleTestCase

from singleton_models.admin import SingletonModelAdmin


class ExampleSingleton(models.Model):
    class Meta:
        app_label = "tests"


class SingletonModelAdminTests(SimpleTestCase):
    def test_changelist_url_uses_model_name(self):
        model_admin = SingletonModelAdmin(ExampleSingleton, AdminSite())

        urls = model_admin.get_urls()

        self.assertEqual(urls[0].name, "tests_examplesingleton_changelist")

    def test_response_change_uses_the_object_text_in_the_message(self):
        class Request(object):
            POST = {}
            path = "/admin/tests/example/1/"

        class ExampleObject(type(u"")):
            _meta = object()

        class RecordingAdmin(SingletonModelAdmin):
            def message_user(self, request, message):
                self.message = message

        model_admin = RecordingAdmin(ExampleSingleton, AdminSite())

        response = model_admin.response_change(Request(), ExampleObject(u"Home Page"))

        self.assertEqual(
            model_admin.message,
            "Home Page was changed successfully.",
        )
        self.assertEqual(response.url, "../../")

    def test_response_change_continues_when_requested(self):
        class Request:
            POST = {"_continue": ""}
            path = "/admin/tests/example/1/"

        class ExampleObject(str):
            _meta = object()

        class RecordingAdmin(SingletonModelAdmin):
            def message_user(self, request, message):
                self.message = message

        model_admin = RecordingAdmin(ExampleSingleton, AdminSite())

        response = model_admin.response_change(Request(), ExampleObject("Home Page"))

        self.assertEqual(
            model_admin.message,
            "Home Page was changed successfully. You may edit it again below.",
        )
        self.assertEqual(response.url, Request.path)
