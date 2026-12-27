import unittest

import django
from django.conf import settings

from unittest.mock import patch
from django.http import Http404
from django.test import RequestFactory

settings.configure(INSTALLED_APPS=["django.contrib.auth", "django.contrib.contenttypes", "feed"])
django.setup()
from feed.views import Category, CategoryView


class CategoryTests(unittest.TestCase):
    def test_missing_category_raises_http_404(self):
        with patch.object(Category.objects, "all") as queryset:
            queryset.return_value.model = Category
            queryset.return_value.get.side_effect = Category.DoesNotExist
            with self.assertRaises(Http404):
                CategoryView.as_view()(RequestFactory().get("/category/missing/"), slug="missing")
            queryset.return_value.get.assert_called_once_with(slug="missing")
