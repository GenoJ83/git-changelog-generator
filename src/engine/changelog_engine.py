from typing import List
from src.core.commit_model import ConventionalCommit

class ChangelogEngine:
    @staticmethod
    def render_markdown(version: str, commits: List[ConventionalCommit]) -> str:
        lines = [f"# Release {version}\n"]
        feats = [c for c in commits if c.commit_type == "feat"]
        fixes = [c for c in commits if c.commit_type == "fix"]
        if feats:
            lines.append("### Features")
            for f in feats: lines.append(f"- **{f.scope or 'core'}**: {f.description} ({f.hash_val[:7]})")
        if fixes:
            lines.append("\n### Bug Fixes")
            for fx in fixes: lines.append(f"- **{fx.scope or 'core'}**: {fx.description} ({fx.hash_val[:7]})")
        return "\n".join(lines)
