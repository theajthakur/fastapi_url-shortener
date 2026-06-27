import re

def url_validator(url: str) -> bool:
    url_pattern = re.compile(
        r"^https?://(?:[-\w.]|%[\da-fA-F]{2})+(?::\d+)?(?:/[^\s]*)?$"
    )
    return bool(url_pattern.fullmatch(url))