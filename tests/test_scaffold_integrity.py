"""Integrity checks for the antigravity-scaffold convention.

Validates the contracts the scaffold relies on:
  1. opencode.jsonc and .opencode/ are absent (pure Antigravity layout).
  2. .agents/agents/*.md frontmatter uses valid Antigravity subagent keys.
  3. .agents/skills/*/SKILL.md has a valid kebab-case name matching its folder and a description.
  4. root AGENTS.md is <= 150 lines and every path it names in backticks exists.
  5. SCAFFOLD-VERSION matches newest CHANGELOG.md heading, and templates carry provenance block.
  6. No secrets / public IPs / credentials-in-URL are committed.

Stdlib-only: `unittest`, `re`, `ipaddress`, `pathlib`.
"""
from __future__ import annotations

import ipaddress
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

OPENCODE_ONLY_AGENT_KEYS = {"mode", "permissions", "permission", "allowed-tools", "prompt", "maxSteps"}
REQUIRED_AGY_AGENT_KEYS = {"name", "description", "subagent", "mainAgent", "tools"}
KNOWN_EXT = (".md", ".py", ".jsonc", ".json", ".yml", ".yaml", ".sh", ".toml", ".txt")

SECRET_RE = re.compile(
    r"(?:api[_-]?key|secret|password|token|ghp_|github_pat_)\s*[:=]\s*['\"]?[^'\"\s]+",
    re.IGNORECASE,
)
URL_CRED_RE = re.compile(r"://[^\s]*" r"@")
IPV4_RE = re.compile(r"\d{1,3}(?:\.\d{1,3}){3}")


def frontmatter_block(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return ""
    block = []
    for line in lines[1:]:
        if line.strip() == "---":
            break
        block.append(line)
    return "\n".join(block)


def frontmatter_top_level_keys(path: Path) -> set[str]:
    keys = set()
    for line in frontmatter_block(path).splitlines():
        m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*)\s*:", line)
        if m:
            keys.add(m.group(1))
    return keys


def frontmatter_value(path: Path, key: str) -> str | None:
    for line in frontmatter_block(path).splitlines():
        m = re.match(r"^%s\s*:\s*(.*?)\s*$" % re.escape(key), line)
        if m:
            return m.group(1)
    return None


def inline_backtick_tokens(text: str) -> list[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    return re.findall(r"`([^`\n]+)`", text)


def is_private_ip(candidate: str) -> bool:
    try:
        return not ipaddress.ip_address(candidate).is_global
    except ValueError:
        return True


class ScaffoldIntegrityTest(unittest.TestCase):

    def test_no_legacy_opencode_files(self):
        self.assertFalse((ROOT / "opencode.jsonc").exists(), "opencode.jsonc should not exist in antigravity-scaffold")
        self.assertFalse((ROOT / ".opencode").exists(), ".opencode/ should not exist in antigravity-scaffold")

    def test_agent_frontmatter_is_valid_antigravity(self):
        agents_dir = ROOT / ".agents" / "agents"
        files = sorted(agents_dir.glob("*.md"))
        self.assertTrue(files, "no .agents/agents/*.md files found")
        for f in files:
            keys = frontmatter_top_level_keys(f)
            missing = REQUIRED_AGY_AGENT_KEYS - keys
            self.assertEqual(missing, set(), f"{f.name}: missing required Antigravity keys {missing}")
            bad = OPENCODE_ONLY_AGENT_KEYS & keys
            self.assertEqual(bad, set(), f"{f.name}: OpenCode-only keys present {bad}")
            self.assertEqual(frontmatter_value(f, "subagent"), "true", f"{f.name}: subagent must be true")
            self.assertEqual(frontmatter_value(f, "mainAgent"), "false", f"{f.name}: mainAgent must be false")

    def test_skill_frontmatter_valid(self):
        skills_dir = ROOT / ".agents" / "skills"
        files = sorted(skills_dir.glob("*/SKILL.md"))
        self.assertGreaterEqual(len(files), 5, "expected at least 5 core workspace skills")
        kebab = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        for f in files:
            name = frontmatter_value(f, "name")
            desc = frontmatter_value(f, "description")
            self.assertIsNotNone(name, f"{f}: missing name")
            self.assertEqual(name, f.parent.name, f"{f}: name '{name}' != directory '{f.parent.name}'")
            self.assertRegex(name, kebab, f"{f}: name not kebab-case")
            self.assertTrue(desc, f"{f}: missing/empty description")

    def test_agents_md_lines_and_paths(self):
        path = ROOT / "AGENTS.md"
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertLessEqual(len(lines), 150, f"AGENTS.md is {len(lines)} lines (>150)")
        self.assertLessEqual(len(text.encode("utf-8")), 24000, "AGENTS.md exceeds Antigravity 24 KB limit")
        missing = []
        for token in inline_backtick_tokens(text):
            if " " in token or token.startswith(("/", "~", "<", "(")) or "*" in token:
                continue
            looks_like_path = "/" in token or token.endswith(KNOWN_EXT)
            if not looks_like_path:
                continue
            if not (ROOT / token).exists():
                missing.append(token)
        self.assertEqual(missing, [], f"AGENTS.md references missing paths: {missing}")

    def test_scaffold_version_marker_matches_changelog(self):
        marker = ROOT / "SCAFFOLD-VERSION"
        self.assertTrue(marker.exists(), "SCAFFOLD-VERSION missing")
        fields = dict(
            line.split("=", 1) for line in marker.read_text(encoding="utf-8").splitlines() if "=" in line
        )
        self.assertEqual(
            set(fields),
            {"upstream", "version", "ref", "template", "instantiated"},
        )
        self.assertEqual(fields["upstream"], "f43d/antigravity-scaffold")
        headings = re.findall(r"^## \[v([0-9.]+)\]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        self.assertTrue(headings, "no versioned CHANGELOG heading found")
        self.assertEqual(fields["version"], headings[0], "marker version != newest CHANGELOG")

    def test_every_template_carries_the_provenance_block(self):
        templates = sorted((ROOT / "templates" / "agents").glob("AGENTS.*.md"))
        self.assertGreaterEqual(len(templates), 5)
        for f in templates:
            self.assertIn("## Scaffold provenance & update check", f.read_text(encoding="utf-8"), f"{f.name}")

    def test_no_secrets_or_public_ips(self):
        findings = []
        skip_dirs = {".git", "__pycache__", "tests", ".venv", "node_modules", ".idea", ".vscode"}
        for p in ROOT.rglob("*"):
            if not p.is_file():
                continue
            if any(part in skip_dirs for part in p.parts):
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            rel = str(p.relative_to(ROOT))
            for m in SECRET_RE.finditer(text):
                line = text[:m.start()].count("\n") + 1
                findings.append(f"{rel}:{line}: secret-looking '{m.group(0)[:40]}'")
            for m in URL_CRED_RE.finditer(text):
                line = text[:m.start()].count("\n") + 1
                findings.append(f"{rel}:{line}: credentials in URL")
            for m in IPV4_RE.finditer(text):
                if not is_private_ip(m.group(0)):
                    line = text[:m.start()].count("\n") + 1
                    findings.append(f"{rel}:{line}: public IP '{m.group(0)}'")
        self.assertEqual(findings, [], "leak scan failed:\n" + "\n".join(findings))


if __name__ == "__main__":
    unittest.main()
