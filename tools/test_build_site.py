"""Tests for build_site.sh, in a repository of their own with a false zensical and empty checks: the script empties its
output folder. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_site.sh")
# Writes in site_dir the configuration that it inherits, or fails after writing if there is a file called «broken»
ZENSICAL = """#!/usr/bin/env bash
set -e
while [ $# -gt 0 ]; do [ "$1" = --config-file ] && config="$2"; shift; done
site="$(sed -n 's/^site_dir: //p' "$config")"
mkdir -p "$site/assets"
sed -n 's/^INHERIT: //p' "$config" > "$site/index.html"
[ ! -e broken ]
"""


class BuildSiteTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(os.path.realpath(self.tmp.name), "work", "nuba-docs")
        for path in ("docs/index.md", "mkdocs.yml", "mkdocs-preview.yml", "tools/check_theme.py", "tools/check_pages.py",
                     "tools/check_nav.py", "tools/check_site.py", "tools/write_redirects.py", "tools/write_help.py"):
            self.write(path, "")
        shutil.copy(SCRIPT, os.path.join(self.root, "tools", "build_site.sh"))
        self.write("bin/zensical", ZENSICAL)
        os.chmod(os.path.join(self.root, "bin", "zensical"), 0o755)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        full = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def read(self, path):
        with open(os.path.join(self.root, path), encoding="utf-8") as f:
            return f.read()

    def build(self, *args):
        env = dict(os.environ, PATH=os.path.join(self.root, "bin") + os.pathsep + os.environ["PATH"])
        return subprocess.run(["bash", "tools/build_site.sh", *args], cwd=self.root, env=env, capture_output=True,
                              text=True)

    def files(self):
        return sorted(os.path.relpath(os.path.join(folder, name), self.root)
                      for folder, _, names in os.walk(self.root) for name in names)

    def test_site_replaces_what_the_folder_had(self):
        self.write("site/old/index.html", "antigua")
        self.assertEqual(0, self.build("site").returncode)
        self.assertEqual("mkdocs.yml\n", self.read("site/index.html"))
        self.assertFalse(os.path.exists(os.path.join(self.root, "site", "old")))

    def test_preview_goes_inside_the_site_with_its_own_configuration(self):
        self.assertEqual(0, self.build("site").returncode)
        self.assertEqual(0, self.build("--preview", "site/preview").returncode)
        self.assertEqual("mkdocs.yml\n", self.read("site/index.html"))
        self.assertEqual("mkdocs-preview.yml\n", self.read("site/preview/index.html"))

    def test_folder_out_of_the_repository(self):
        self.assertEqual(0, self.build("../_site").returncode)
        self.assertEqual("mkdocs.yml\n", self.read("../_site/index.html"))

    def test_failed_build_keeps_the_site_there_was_and_leaves_nothing_behind(self):
        self.write("site/index.html", "anterior")
        self.write("broken", "")
        before = self.files()
        self.assertNotEqual(0, self.build("site").returncode)
        self.assertEqual("anterior", self.read("site/index.html"))
        self.assertEqual(before, self.files())

    def test_folder_with_other_things_is_refused_and_kept(self):
        self.write("sites/index.html", "otra carpeta")
        self.write("../notes.txt", "fuera del repositorio")
        before = self.files()
        for out in (".", "..", "../..", "docs", "docs/new", "sites", "tools"):
            with self.subTest(out=out):
                self.assertEqual(2, self.build(out).returncode)
                self.assertEqual(before, self.files())
                self.assertTrue(os.path.exists(os.path.join(self.root, "..", "notes.txt")))


if __name__ == "__main__":
    unittest.main()
