import re
from urllib.parse import urlparse


def is_url_valid(url):
    url_pattern = re.compile(
        r'^(https?|ftp):\/\/((([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,})|localhost|\d{1,3}(\.\d{1,3}){3})(:\d{1,5})?(\/[^\s?#]*)?(\?[^\s#]*)?(#[^\s]*)?$'
    )

    matches_url_pattern = bool(url_pattern.match(url))

    parsed_url = urlparse(url)

    has_scheme = bool(parsed_url.scheme)
    has_domain = bool(parsed_url.netloc)

    is_valid = (
        matches_url_pattern
        and has_scheme
        and has_domain
    )

    return {
        "valid": is_valid
    }

