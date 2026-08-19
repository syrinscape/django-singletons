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
