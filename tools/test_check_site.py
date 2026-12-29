"""Tests for check_site.py. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import tempfile
import unittest

from check_site import check, published_file


class PublishedFileTest(unittest.TestCase):

    def test_address_is_the_file_that_answers_it(self):
        self.assertEqual("index.html", published_file("/"))
        self.assertEqual("a/b/index.html", published_file("a/b/"))
        self.assertEqual("a/b/index.html", published_file("/a/b/"))
        self.assertEqual("a/b/index.html", published_file("a/b"))
        self.assertEqual("sitemap.xml", published_file("sitemap.xml"))


class CheckSiteTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.site = os.path.join(self.tmp.name, "site")
        self.published = os.path.join(self.tmp.name, "published.txt")
        self.redirects = os.path.join(self.tmp.name, "redirects.yml")
        self.write(self.site, "index.html", "<p>Inicio</p>")
        self.write_not_found("<h1>Esta página no existe</h1><a href=/ class=md-button>Ir al inicio</a>")
        self.write(self.site, "admin/users/create-user/index.html", "<p>Crear</p>")
        self.write(self.site, "user-guide/create-user/index.html", "<p>Salto</p>")
        self.write(self.tmp.name, "redirects.yml", "user-guide/create-user.md: admin/users/create-user.md\n")
        self.write(self.tmp.name, "published.txt", "# Sitio publicado\n/\n\nuser-guide/create-user/\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, root, path, text):
        full = os.path.join(root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def write_not_found(self, content, home="/"):
        self.write(self.site, "404.html", f'<a href={home} class="md-header__button md-logo"><img src=/logo.svg></a>'
                                          f"<article class=md-content__inner>{content}</article><a href={home}>Inicio</a>")

    def errors(self):
        return check(self.site, self.published, self.redirects)

    def test_site_that_answers_every_address_passes(self):
        self.assertEqual([], self.errors())

    def test_published_address_without_page_or_redirect_fails(self):
        self.write(self.tmp.name, "published.txt", "/\nuser-guide/find-user/\n")
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("user-guide/find-user/", errors[0])
        self.assertIn("redirects.yml", errors[0])

    def test_redirect_to_a_page_not_in_the_site_fails(self):
        os.remove(os.path.join(self.site, "admin/users/create-user/index.html"))
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("admin/users/create-user.md", errors[0])

    def test_redirect_that_was_not_written_fails(self):
        self.write(self.tmp.name, "published.txt", "/\n")
        os.remove(os.path.join(self.site, "user-guide/create-user/index.html"))
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("write_redirects.py", errors[0])

    def test_not_found_page_of_the_theme_fails(self):
        """What the theme writes if theme/404.html stops being used."""
        self.write_not_found("<h1>404 - Not found</h1><a href=/>Ir al inicio</a>")
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("inglés", errors[0])

    def test_not_found_page_without_a_link_to_the_home_in_its_text_fails(self):
        """The logo and the tabs link the home in every page, so they do not count."""
        self.write_not_found("<h1>Esta página no existe</h1><a href=/admin/>Administrar</a>")
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("portada", errors[0])

    def test_not_found_page_with_a_relative_link_to_the_home_fails(self):
        """The page answers addresses of any depth, and from a/b/c/ a relative link leads somewhere else."""
        self.write_not_found("<h1>Esta página no existe</h1><a href=.>Ir al inicio</a>", home=".")
        self.assertEqual(1, len(self.errors()))

    def test_not_found_page_of_the_preview_links_its_own_home(self):
        self.write_not_found("<h1>Esta página no existe</h1><a href=/preview/>Ir al inicio</a>", home="/preview/")
        self.assertEqual([], self.errors())

    def test_site_without_a_not_found_page_fails(self):
        os.remove(os.path.join(self.site, "404.html"))
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("404.html", errors[0])

    def test_missing_site_fails(self):
        with self.assertRaises(FileNotFoundError):
            check(os.path.join(self.tmp.name, "missing"), self.published, self.redirects)


if __name__ == "__main__":
    unittest.main()
