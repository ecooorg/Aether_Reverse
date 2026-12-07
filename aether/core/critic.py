import fnmatch


def _valid_relative_path(path):
    if not isinstance(path, str) or not path or "\\" in path:
        return None
    normalized = path.removeprefix("./")
    parts = normalized.split("/")
    if normalized.startswith("/") or any(part in ("", ".", "..") for part in parts):
        return None
    return normalized


def _glob_match(path, pattern):
    """Match path segments; '*' stays within one segment and '**' spans directories."""
    path_parts = path.split("/")
    pattern_parts = pattern.split("/")

    def match(path_index, pattern_index):
        if pattern_index == len(pattern_parts):
            return path_index == len(path_parts)
        token = pattern_parts[pattern_index]
        if token == "**":
            return any(
                match(index, pattern_index + 1)
                for index in range(path_index, len(path_parts) + 1)
            )
        return (
            path_index < len(path_parts)
            and fnmatch.fnmatchcase(path_parts[path_index], token)
            and match(path_index + 1, pattern_index + 1)
        )

    return match(0, 0)


def path_decision(path, settings):
    normalized = _valid_relative_path(path)
    if normalized is None:
        return False, "invalid relative path"

    security = settings["security"]
    for prefix in security["protected_paths"]:
        prefix = prefix.rstrip("/")
        if normalized == prefix or normalized.startswith(prefix + "/"):
            return False, f"protected path: {prefix}"
    if normalized == ".github/workflows" or normalized.startswith(".github/workflows/"):
        return False, "all GitHub workflow files are protected"

    patterns = security["allowed_evolution_paths"]
    if not any(_glob_match(normalized, pattern) for pattern in patterns):
        return False, "outside allowed_evolution_paths"
    return True, "allowlisted"
