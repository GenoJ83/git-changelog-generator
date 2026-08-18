class ConventionalCommit:
    def __init__(self, commit_type: str, scope: str, description: str, hash_val: str, is_breaking: bool = False):
        self.commit_type = commit_type
        self.scope = scope
        self.description = description
        self.hash_val = hash_val
        self.is_breaking = is_breaking
