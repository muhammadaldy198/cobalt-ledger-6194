#!/usr/bin/env python3
"""Test suite for Friday Force-Push Excuses entry"""

import unittest
import tempfile
import shutil
import os
import re
from unittest.mock import patch

import main


class TestEntry(unittest.TestCase):
    """Test the excuse generation and output"""

    def setUp(self):
        """Create a temporary directory for test outputs"""
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up temporary directory"""
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_output_file_created(self):
        """Test that the output file is created"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            self.assertTrue(os.path.exists(output_path), "entry.txt was not created")

    def test_exactly_one_line_no_trailing_newline(self):
        """Test that output contains exactly one line with no trailing newline"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertNotIn("\n", content, "Output should not contain newlines")
            self.assertEqual(content, content.strip(), "Output should have no trailing newline")

    def test_char_count_within_bounds(self):
        """Test that the excuse is between 1 and 200 characters"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            char_count = len(content)
            self.assertGreaterEqual(char_count, 1, f"Excuse too short: {char_count} chars")
            self.assertLessEqual(char_count, 200, f"Excuse too long: {char_count} chars")

    def test_contains_friday(self):
        """Test that the excuse contains 'Friday'"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertRegex(content, r"(?i)friday", "Excuse must mention Friday")

    def test_contains_main(self):
        """Test that the excuse contains 'main'"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertRegex(content, r"(?i)main", "Excuse must mention main branch")

    def test_contains_force_push_form(self):
        """Test that the excuse contains a force-push form"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            force_push_pattern = r"(?i)(force[- ]push|forced|force-push|--force)"
            self.assertRegex(content, force_push_pattern, 
                           "Excuse must contain a force-push form")

    def test_single_sentence_ending_punctuation(self):
        """Test that the excuse ends with sentence-ending punctuation"""
        with patch.object(main, 'OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertRegex(content, r"[.!?]$", "Excuse must end with . ! or ?")

    def test_excuse_constant_valid(self):
        """Test that the EXCUSE constant matches all requirements"""
        excuse = main.EXCUSE
        
        # Length check
        self.assertGreaterEqual(len(excuse), 1, "EXCUSE too short")
        self.assertLessEqual(len(excuse), 200, "EXCUSE too long")
        
        # Content checks
        self.assertRegex(excuse, r"(?i)friday", "EXCUSE must mention Friday")
        self.assertRegex(excuse, r"(?i)main", "EXCUSE must mention main")
        self.assertRegex(excuse, r"(?i)(force[- ]push|forced|force-push|--force)", 
                        "EXCUSE must contain force-push form")
        
        # Ending punctuation
        self.assertRegex(excuse, r"[.!?]$", "EXCUSE must end with . ! or ?")
        
        # No newlines
        self.assertNotIn("\n", excuse, "EXCUSE should not contain newlines")


if __name__ == "__main__":
    unittest.main()
