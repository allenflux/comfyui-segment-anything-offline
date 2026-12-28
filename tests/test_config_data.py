"""Exercise the config reader without model imports or downloads."""
import ast
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest


def reader():
    path = Path(__file__).resolve().parents[1] / "local_groundingdino/util/slconfig.py"
    spec = importlib.util.spec_from_file_location("model_config", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.SLConfig


class ModelConfig(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = self.root / "model.cfg.py"
        self.cls = reader()
        self.read = self.cls._file2dict

    def test_literals_and_base_merge(self):
        (self.root / "base.json").write_text('{"dim": 16, "depth": 2}')
        self.config.write_text(
            '"Model settings"\n_base_ = "base.json"\ndim = 32\nlayers = [1, 2]\nfrozen = False'
        )
        before = sys.path.copy()
        values, text = self.read(self.config)
        self.assertEqual(values, dict(dim=32, depth=2, layers=[1, 2], frozen=False))
        self.assertIn("dim = 32", text)
        self.assertEqual(before, sys.path)

    def test_expressions_are_not_configuration(self):
        for text in ("import math", "value = round(2.3)", "value = other"):
            self.config.write_text(text)
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.read(self.config)

    def test_yaml_and_json_require_mappings(self):
        for suffix in (".yaml", ".json"):
            path = self.config.with_suffix(suffix)
            path.write_text("[]")
            with self.assertRaises(ValueError):
                self.read(path)

    def test_confined_acyclic_bases(self):
        for base in ("../outside.py", self.config.name):
            self.config.write_text(f"_base_ = {base!r}")
            with self.subTest(base=base), self.assertRaises(ValueError):
                self.read(self.config)

    def test_cache_link_uses_source_suffix(self):
        cache = self.root / "blobs"
        cache.mkdir()
        blob = cache / "abc123"
        blob.write_text("depth = 2")
        self.config.symlink_to(blob)
        self.assertEqual(self.cls.fromfile(self.config).depth, 2)

    def test_linked_configs_resolve_bases_relative_to_each_snapshot_name(self):
        cache = self.root / "blobs"
        cache.mkdir()
        layers = self.root / "layers"
        layers.mkdir()
        (cache / "abc").write_text('_base_ = "layers/base.py"\nwidth = 8')
        (cache / "def").write_text('_base_ = "defaults.json"\ndepth = 2')
        (cache / "ghi").write_text('{"width": 4, "heads": 3}')
        self.config.symlink_to(cache / "abc")
        (layers / "base.py").symlink_to(cache / "def")
        (layers / "defaults.json").symlink_to(cache / "ghi")

        for collision in (False, True):
            with self.subTest(collision=collision):
                if collision:
                    (cache / "layers").mkdir()
                    (cache / "layers/base.py").write_text("depth = 99")
                    (cache / "defaults.json").write_text('{"heads": 99}')
                values, _ = self.read(self.config)
                self.assertEqual(values, {"width": 8, "depth": 2, "heads": 3})

    def test_linked_entry_keeps_real_directory_and_cycle_checks(self):
        cache = self.root / "blobs"
        cache.mkdir()
        entry = cache / "abc"
        entry.write_text('_base_ = "base.py"')
        self.config.symlink_to(entry)
        base = self.root / "base.py"
        base.write_text("depth = 2")
        with self.assertRaisesRegex(ValueError, "inside the config directory"):
            self.read(self.config)
        base.unlink()
        base.symlink_to(entry)
        with self.assertRaisesRegex(ValueError, "Cyclic"):
            self.read(self.config)

    def test_base_links_cannot_escape_or_hide_cycles(self):
        sub = self.root / "nested"
        sub.mkdir()
        entry = sub / "config.py"
        entry.write_text('_base_ = "base.py"')
        self.config.write_text("depth = 2")
        alias = sub / "base.py"
        for target in (self.config, entry):
            alias.symlink_to(target)
            with self.subTest(target=target), self.assertRaises(ValueError):
                self.cls.fromfile(entry)
            alias.unlink()

    def round_trip(self, data):
        cfg = self.cls(data)
        text = cfg.dump()
        self.assertFalse(any(isinstance(n, ast.Call) for n in ast.walk(ast.parse(text))))
        cfg.dump(self.config)
        self.assertEqual(self.config.read_text(), text)
        reloaded = self.cls.fromfile(self.config)
        self.assertEqual(reloaded["model"], data["model"])

    def test_nested_model_round_trip(self):
        self.round_trip({"model": {"depth": 2, "options": {"layer-name": "a'b", "size": (1, 2)}}})

    def test_list_of_dicts_round_trip(self):
        self.round_trip({"model": [{"depth": 1, "tags": ["a", "b"]}, {"depth": 2, "bias": None}]})
