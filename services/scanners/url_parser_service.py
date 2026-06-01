from urllib.parse import urlparse


def parse_url_details(url):
    parsed_url = urlparse(url)
    return {
        "scheme": parsed_url.scheme,
        "domain": parsed_url.netloc,
        "path": parsed_url.path,
        "port": parsed_url.port,
        "domain_name": parsed_url.hostname,
        "fragment": parsed_url.fragment,
        "query": parsed_url.query,
        "params": parsed_url.params,
        "password": parsed_url.password,
    }

