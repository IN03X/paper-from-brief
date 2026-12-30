"""Automated skill integrity, CLI, and unit/regression test suite for paper-from-brief 0.2.3."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import combinations  # noqa: E402
import intake  # noqa: E402
import manuscript_check  # noqa: E402
import outline  # noqa: E402
import pdf_visual_audit  # noqa: E402


class SkillPackageTests(unittest.TestCase):
    def test_skill_frontmatter_and_laws(self):
        skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        parts = skill_md.split("---", 2)
        self.assertEqual(len(parts), 3, "SKILL.md must have valid YAML frontmatter")
        meta = yaml.safe_load(parts[1])
        self.assertEqual(meta.get("name"), "paper-from-brief")
        self.assertTrue(isinstance(meta.get("description"), str) and len(meta["description"]) > 20)
        self.assertEqual(str(meta.get("metadata", {}).get("version")), "0.2.3")
        body = parts[2]
        laws_block = body.split("## Six Hard Writing Laws", 1)[-1].split("## Five-Stage", 1)[0]
        self.assertEqual(re.findall(r"^(\d+)\. \*\*", laws_block, re.M), ["1", "2", "3", "4", "5", "6"])

    def test_one_hop_links_and_assets(self):
        skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        refs = re.findall(r"\[[^\]]+\]\(([^)]+)\)", skill_md)
        self.assertTrue(refs, "SKILL.md must link to stage references")
        for target in refs:
            if "://" in target or target.startswith("#"):
                continue
            p = (SKILL_ROOT / target.split("#", 1)[0]).resolve()
            self.assertTrue(p.is_file(), f"Broken link in SKILL.md: {target}")
        self.assertTrue((SKILL_ROOT / "assets" / "airy-short-paper.tex").is_file())

    def test_openai_yaml_contract(self):
        data = yaml.safe_load((SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8"))
        iface = data.get("interface", {})
        self.assertTrue(iface.get("display_name"))
        self.assertTrue(iface.get("short_description"))
        self.assertIn("$paper-from-brief", iface.get("default_prompt", ""))

    def test_scripts_help_cli(self):
        for script in ("intake.py", "outline.py", "combinations.py", "manuscript_check.py", "pdf_visual_audit.py"):
            proc = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS_DIR / script), "--help"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, f"{script} --help failed: {proc.stderr}")


class IntakeTests(unittest.TestCase):
    def test_intake_scans_roots_csv_tsv_bib_images(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            inp = root / "input"
            data = root / "data"
            inp.mkdir()
            data.mkdir()
            (inp / "brief.md").write_text("# Test brief\n", encoding="utf-8")
            (inp / "access.json").write_text(json.dumps({"roots": [str(data)]}), encoding="utf-8")
            (data / "scores.csv").write_text("method,val\nA,1.0\nB,2.0\n", encoding="utf-8")
            (data / "conds.tsv").write_text("sys\tc1\nS1\t1\n", encoding="utf-8")
            (data / "refs.bib").write_text("@article{k1,title={T1}}\n@inproceedings{k2,title={T2}}\n", encoding="utf-8")
            Image.new("RGB", (64, 48), (120, 120, 120)).save(data / "fig.png")
            doc = intake.run_intake(root)
            self.assertEqual(len(doc["roots"]), 1)
            r0 = doc["roots"][0]
            self.assertEqual(r0["tabular_files"]["scores.csv"]["rows"], 2)
            self.assertEqual(r0["tabular_files"]["conds.tsv"]["rows"], 1)
            self.assertEqual(r0["bib_files"]["refs.bib"]["entries"], 2)
            self.assertEqual(r0["image_files"]["fig.png"]["width"], 64)


class OutlineAndCombinationsTests(unittest.TestCase):
    def test_outline_rejects_single_subsection_and_renders_valid(self):
        bad = {"title": "Test Paper", "sections": {"Method": ["Only One"]}}
        with self.assertRaises(ValueError):
            outline.render(bad)
        good = {"title": "Test Paper", "sections": {"Method": ["Setup", "Objective"], "Results": []}}
        rendered = outline.render(good)
        self.assertIn("## 1. Introduction", rendered)
        self.assertIn("## 2. Method", rendered)
        self.assertIn("### 2.1. Setup", rendered)
        self.assertIn("## 4. Conclusion", rendered)

    def test_combinations_expand_and_exclude(self):
        spec = {
            "axes": {"A": ["x", "y"], "B": ["1", "2"]},
            "exclude": [{"when": {"A": "y", "B": "2"}, "reason": "redundant"}],
        }
        names, kept, dropped = combinations.expand(spec)
        self.assertEqual(names, ["A", "B"])
        self.assertEqual(len(kept), 3)
        self.assertEqual(len(dropped), 1)


class ManuscriptAndPdfAuditTests(unittest.TestCase):
    def _sample_tex(self, p4_extra="", abs_block=None, p3_open="Two factors limit existing designs.",
                    extra_body="", intro_float=""):
        abs_tex = abs_block or (
            "\\begin{abstract}\n"
            + " ".join(["Short clear sentence explains one concrete step."] * 20)
            + "\n\\end{abstract}\n"
        )
        p1 = " ".join(["Everyday systems need clear measurements to locate signals reliably."] * 8)
        p2 = " ".join(["Prior systems vary across sensors and processing stages \\cite{a,b}."] * 10)
        p3 = p3_open + " " + " ".join(["First, hardware constraints alter layout. Second, datasets differ."] * 6)
        p4 = " ".join(["We built a modular platform that separates placement from capture."] * 6) + " " + p4_extra
        return (
            "\\documentclass{article}\n\\begin{document}\n"
            + abs_tex
            + "\\section{Introduction}\n"
            + f"{p1}\n\n{p2}\n\n{p3}\n\n{p4}\n"
            + intro_float
            + "\\section{Method}\n"
            + "The pipeline processes each channel uniformly.\n"
            + extra_body
            + "\n\\end{document}\n"
        )

    def test_clean_manuscript_passes(self):
        with tempfile.TemporaryDirectory() as td:
            tex_p = Path(td) / "main.tex"
            tex_p.write_text(self._sample_tex(), encoding="utf-8")
            res = manuscript_check.check_manuscript(tex_p, None, None, [])
            self.assertEqual(res["fail_count"], 0, res)

    def test_fontsize_wrapped_abstract_and_twocol_figure_roadmap(self):
        abs_block = (
            "{\\normalsize\\centering{\\fontsize{11.7}{14}\\selectfont\\textbf{Abstract}\\par}"
            "\\vspace{1pt}\\fontsize{10}{13.33}\\selectfont\\raggedright\n"
            + " ".join(["Short clear sentence explains one concrete step."] * 20)
            + "\n\\par}\n"
        )
        intro_float = (
            "\n\\begin{figure*}[t]\n\\centering\\fbox{fig}\n\\end{figure*}\n\n"
            "This paper is organized as follows: Section 2 describes the method, and Section 3 concludes.\n"
            "\\setlength{\\textfloatsep}{4pt plus 1pt minus 1pt}\n"
        )
        with tempfile.TemporaryDirectory() as td:
            tex_p = Path(td) / "main.tex"
            tex_p.write_text(self._sample_tex(abs_block=abs_block, intro_float=intro_float), encoding="utf-8")
            res = manuscript_check.check_manuscript(tex_p, None, None, [])
            self.assertEqual(res["fail_count"], 0, res)
            self.assertGreater(res["metrics"]["abstract_words"], 100)
            self.assertEqual(res["metrics"]["intro_paragraphs"], 4)

    def test_rejects_p4_bloat_rhetorical_p3_disclaimers_leaks_and_percent(self):
        with tempfile.TemporaryDirectory() as td:
            tex_p = Path(td) / "main.tex"
            p4_bloat = " ".join(["Detailed implementation parameters belong in Section 3."] * 35)
            extra = (
                "Without having executed training, we inspect scores.csv, emptyH_01, and P17.\n"
                "We evaluated 287 jobs (430,758 rows) and flagged coded evaluation rows plus QC-flagged rows.\n"
                "Buckets show quality-flagged inputs, hard failures, expected fields, and uncalibrated playback notes.\n"
                "Table headers report Passing / 32 channels across evidence rows.\n"
                "We achieve 95% accuracy on test.\n"
            )
            tex_p.write_text(
                self._sample_tex(p4_extra=p4_bloat, p3_open="Why do designs fail?", extra_body=extra),
                encoding="utf-8",
            )
            res = manuscript_check.check_manuscript(tex_p, None, None, ["P17"])
            ids = {f["id"] for f in res["findings"] if f["severity"] == "FAIL"}
            warn_ids = {f["id"] for f in res["findings"] if f["severity"] == "WARN"}
            self.assertTrue({"INT_BAL", "INT2", "VOICE", "LEAK", "TEX"}.issubset(ids), res)
            self.assertIn("JARGON", warn_ids, res)
            jargon_msgs = " ".join(f["message"] for f in res["findings"] if f["id"] == "JARGON")
            for tok in ("quality-flagged", "hard failures", "expected fields", "uncalibrated playback notes"):
                self.assertIn(tok, jargon_msgs)
            voice_msgs = " ".join(f["message"] for f in res["findings"] if f["id"] == "VOICE")
            self.assertIn("Passing / 32", voice_msgs)
            self.assertIn("QC-flagged rows", voice_msgs)
            self.assertIn("coded evaluation rows", voice_msgs)
            leak_msgs = " ".join(f["message"] for f in res["findings"] if f["id"] == "LEAK")
            self.assertIn("emptyH_01", leak_msgs)

    def test_pdf_visual_audit_missing_fails(self):
        res = pdf_visual_audit.audit_pdf(Path("nonexistent_file_12345.pdf"))
        self.assertEqual(res["fail_count"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
