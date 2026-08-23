import re
from src.core.commit_model import ConventionalCommit

class CommitParser:
    REGEX = re.compile(r"^(\w+)(?:\(([^)]+)\))?(!)?:\s*(.+)$")

    @classmethod
    def parse_message(cls, hash_val: str, message: str) -> ConventionalCommit:
        match = cls.REGEX.match(message.strip())
        if match:
            ctype, scope, breaking_mark, desc = match.groups()
            return ConventionalCommit(ctype, scope or "", desc, hash_val, bool(breaking_mark))
        return ConventionalCommit("chore", "", message.strip(), hash_val, False)
