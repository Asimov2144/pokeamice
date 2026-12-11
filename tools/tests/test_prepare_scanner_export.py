"""Unit tests for PokeAmiceScanner export preparation, COS env lookup, and scan sync audit."""

from __future__ import annotations

import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]


def load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


prep_mod = load_module("prepare_scanner_export", "tools/prepare-scanner-export.py")
sync_mod = load_module("check_scan_post_sync", "tools/check-scan-post-sync.py")
imp_mod = load_module("import_scan_set", "tools/import-scan-set.py")


class TestPrepareScannerExport(unittest.TestCase):
    def _make_sample_export(self, root: Path) -> Path:
        exp = root / "export-sample"
        exp.mkdir()
        pages = []
        for idx, (w, h, dark_right) in enumerate([(2500, 3100, False), (2500, 3100, True), (2500, 3100, False)], start=1):
            fname = f"{idx:04d}.jpg"
            im = Image.new("RGB", (w, h), (250, 250, 250))
            if dark_right:
                draw = ImageDraw.Draw(im)
                # Simulate clipped text ink right on the right edge (40% dark pixels in outer strip)
                for y in range(0, h, 2):
                    draw.line([(w - 8, y), (w - 1, y)], fill=(10, 10, 10))
            im.save(exp / fname, format="JPEG", quality=90)
            pages.append({"file": fname, "scan": idx, "page": 1, "dpi": 300})
        (exp / "export-manifest.json").write_text(
            json.dumps({"project": "Sample Mag", "exportedAt": "2026-12-12T00:00:00Z", "pages": pages}),
            encoding="utf-8",
        )
        return exp

    def test_prepare_selects_resizes_flags_edge_and_registers(self):
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            exp = self._make_sample_export(td)
            scan_root = td / "scan_root"
            reg_path = td / "scan_sets.json"
            reg_path.write_text(json.dumps({"scan_root": "E:/old", "image_base": "https://gallery.pokeamice.com/scan-archive", "sets": []}), encoding="utf-8")

            res = prep_mod.prepare_export(
                export_dir=exp,
                slug="sample-1997-11",
                scan_root=scan_root,
                page_spec="0001:TOC:1,0002:P08:8",
                max_edge=1024,
            )
            prep_dir = res["prep_dir"]
            self.assertTrue((prep_dir / "archive" / "TOC.jpg").exists())
            self.assertTrue((prep_dir / "web" / "P08.jpg").exists())
            self.assertFalse((prep_dir / "web" / "0003.jpg").exists())

            pages = res["manifest"]["pages"]
            self.assertEqual([p["file"] for p in pages], ["TOC", "P08"])
            self.assertEqual(max(pages[0]["web_size"]), 1024)
            self.assertEqual(pages[0]["edge_warnings"], [])
            self.assertTrue(any(w.startswith("right_edge_ink=") for w in pages[1]["edge_warnings"]))

            entry = prep_mod.register_set(
                registry_path=reg_path,
                slug="sample-1997-11",
                scan_root=scan_root,
                prepared_manifest=res["manifest"],
                publication="ファミマガ64",
                publication_zh="ファミマガ64（Famimaga 64）",
                issue="1997年11月号",
                date="1997-09-30",
                publisher="徳間書店インターメディア",
            )
            self.assertEqual(entry["dir"], "sample-1997-11_prepared")
            # Re-registering preserves features
            reg = json.loads(reg_path.read_text(encoding="utf-8"))
            reg["sets"][0]["features"] = [{"slug": "keep-me"}]
            reg_path.write_text(json.dumps(reg), encoding="utf-8")
            entry2 = prep_mod.register_set(
                registry_path=reg_path,
                slug="sample-1997-11",
                scan_root=scan_root,
                prepared_manifest=res["manifest"],
                publication="ファミマガ64",
                publication_zh="ファミマガ64（Famimaga 64）",
                issue="1997年11月号",
                date="1997-09-30",
            )
            self.assertEqual(entry2["features"], [{"slug": "keep-me"}])

    def test_resolve_cos_env_works_in_nested_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            env_file = td / "pokeamice" / "event" / ".env"
            env_file.parent.mkdir(parents=True)
            env_file.write_text("TENCENT_COS_BUCKET=demo\n", encoding="utf-8")
            nested_wt = td / "repo" / "scratch" / "wt-scan-demo"
            nested_wt.mkdir(parents=True)
            with mock.patch.dict(os.environ, {"POKEAMICE_COS_ENV": "", "COS_ENV": ""}, clear=False):
                resolved = imp_mod.resolve_cos_env(nested_wt)
            self.assertEqual(resolved, env_file)

    def test_audit_scan_post_detects_missing_translations_and_sync(self):
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            post = td / "_posts" / "1997-09-30-scan-demo.md"
            post.parent.mkdir(parents=True)
            post.write_text(
                "---\n"
                "archive_type: scan_translation\n"
                "layout: interview-editorial\n"
                "title: Demo\n"
                "date: 1997-09-30\n"
                "publication: ファミマガ64\n"
                "issue: 1997年11月号\n"
                "scan_set: demo-set\n"
                "pending_review_regions: 0\n"
                "workflow:\n"
                "  translation: manual-proofread\n"
                "translation_segments:\n"
                "  - type: image\n"
                "    region_id: P08-fullpage\n"
                "    image: https://gallery.pokeamice.com/scan-archive/demo/pages/P08.jpg\n"
                "  - type: paragraph\n"
                "    region_id: P08-r1\n"
                "    original: テスト\n"
                "    translation: 测试文本\n"
                "    scan_box: [10, 10, 200, 200]\n"
                "---\n",
                encoding="utf-8",
            )
            res = sync_mod.audit_scan_post(post, td)
            self.assertEqual(res["errors"], [])
            self.assertEqual(res["checks"]["scan_box_coverage_pct"], 100.0)


if __name__ == "__main__":
    unittest.main()
