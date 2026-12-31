from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return ["home"]

    def location(self, item):
        return reverse(item)


class RollCallSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return ['roll_call:committees']

    def location(self, item):
        return reverse(item)