from pydantic import HttpUrl, TypeAdapter, ValidationError

def url_validator(url: str) -> bool:
    ta = TypeAdapter(HttpUrl)
    try:
        ta.validate_python(url)
        return True
    except ValidationError:
        return False