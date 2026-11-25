import os, sys, json, math, re, hashlib, sqlite3, plistlib, shutil, subprocess, tempfile, unittest
import unittest
import tempfile
import os
from dockerfile_hardening_linter import DockerfileLinter

class TestDockerfileLinter(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.dockerfile_path = os.path.join(self.temp_dir.name, 'Dockerfile')
        self.normalized_path = os.path.realpath(self.dockerfile_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_check_root_user(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("USER root\n")
        linter = DockerfileLinter(self.normalized_path)
        linter.check_root_user()
        self.assertIn("Running as root user.", linter.issues)

    def test_check_latest_tags(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:latest\n")
        linter = DockerfileLinter(self.normalized_path)
        linter.check_latest_tags()
        self.assertIn("Using latest tag for base image.", linter.issues)

    def test_check_embedded_secrets(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("ENV API_KEY=mysecret\n")
        linter = DockerfileLinter(self.normalized_path)
        linter.check_embedded_secrets()
        self.assertIn("Embedded secrets found.", linter.issues)

    def test_check_add_misuse(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("ADD file.tar /\n")
        linter = DockerfileLinter(self.normalized_path)
        linter.check_add_misuse()
        self.assertIn("Misuse of ADD instruction.", linter.issues)

    def test_check_missing_healthcheck(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\n")
        linter = DockerfileLinter(self.normalized_path)
        linter.check_missing_healthcheck()
        self.assertIn("Missing HEALTHCHECK instruction.", linter.issues)

    def test_audit_no_issues(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertEqual(issues, [])

    def test_audit_all_issues(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:latest\nUSER root\nADD file.tar /\nENV API_KEY=mysecret\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertIn("Running as root user.", issues)
        self.assertIn("Using latest tag for base image.", issues)
        self.assertIn("Embedded secrets found.", issues)
        self.assertIn("Misuse of ADD instruction.", issues)
        self.assertIn("Missing HEALTHCHECK instruction.", issues)

    def test_audit_mixed_issues(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nADD file.tar /\nENV API_KEY=mysecret\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertIn("Embedded secrets found.", issues)
        self.assertIn("Misuse of ADD instruction.", issues)
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Missing HEALTHCHECK instruction.", issues)

    def test_audit_empty_file(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertIn("Missing HEALTHCHECK instruction.", issues)
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)

    def test_audit_no_healthcheck(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertIn("Missing HEALTHCHECK instruction.", issues)
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)

    def test_audit_no_root_user(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)
        self.assertNotIn("Missing HEALTHCHECK instruction.", issues)

    def test_audit_no_latest_tag(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)
        self.assertNotIn("Missing HEALTHCHECK instruction.", issues)

    def test_audit_no_embedded_secrets(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)
        self.assertNotIn("Missing HEALTHCHECK instruction.", issues)

    def test_audit_no_add_misuse(self):
        with open(self.dockerfile_path, 'w') as f:
            f.write("FROM ubuntu:20.04\nUSER 1000\nHEALTHCHECK CMD curl --fail http://localhost/ || exit 1\n")
        linter = DockerfileLinter(self.normalized_path)
        issues = linter.audit()
        self.assertNotIn("Running as root user.", issues)
        self.assertNotIn("Using latest tag for base image.", issues)
        self.assertNotIn("Embedded secrets found.", issues)
        self.assertNotIn("Misuse of ADD instruction.", issues)
        self.assertNotIn("Missing HEALTHCHECK instruction.", issues)