import os
import tempfile
import unittest

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts import node_env


class NodeEnvTest(unittest.TestCase):
    def test_locate_skips_dirs_without_node(self):
        with tempfile.TemporaryDirectory() as tmp:
            empty = os.path.join(tmp, "empty")
            os.makedirs(empty)
            original = node_env.candidates
            node_env.candidates = lambda: [empty, "/definitely/not/here"]
            try:
                self.assertIsNone(node_env.locate())
            finally:
                node_env.candidates = original

    def test_locate_finds_dir_with_node(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "withnode"))
            open(os.path.join(tmp, "withnode", "node"), "w").close()
            original = node_env.candidates
            node_env.candidates = lambda: [os.path.join(tmp, "withnode")]
            try:
                self.assertEqual(node_env.locate(), os.path.join(tmp, "withnode"))
            finally:
                node_env.candidates = original

    def test_windows_uses_node_exe(self):
        original = node_env.WINDOWS
        node_env.WINDOWS = True
        try:
            self.assertEqual(node_env.node_bin("node"), "node.exe")
            self.assertEqual(node_env.node_bin("npx"), "npx.exe")
            with tempfile.TemporaryDirectory() as tmp:
                os.makedirs(os.path.join(tmp, "win"))
                open(os.path.join(tmp, "win", "node.exe"), "w").close()
                node_env.candidates = lambda: [os.path.join(tmp, "win")]
                try:
                    self.assertEqual(node_env.locate(), os.path.join(tmp, "win"))
                finally:
                    node_env.candidates = lambda: []
        finally:
            node_env.WINDOWS = original


if __name__ == "__main__":
    unittest.main()
