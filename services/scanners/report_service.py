from .dns_service import resolve_domain_ip
from .protocol_service import analyze_protocol
from .url_parser_service import parse_url_details
from .url_validation_service import is_url_valid


def url_scans(url: str):
    return build_scan_report(url)


def build_scan_report(url):
    validation_result = is_url_valid(url)
    safety_score = 0
    if not validation_result["valid"]:
        return {
            "status": "failed",
            "message": "Invalid URL"
        }

    url_info = parse_url_details(url)
    safety_score += 30

    domain_name = url_info.get("domain_name")
    dns_report = resolve_domain_ip(domain_name) if domain_name else {
        "DNS_status": False,
        "error_type": "InvalidDomain",
        "error": "Domain name missing"
    }
    protocol_report = analyze_protocol(url_info.get("scheme", ""))
    if dns_report["DNS_status"]:
        safety_score += 20
    if protocol_report["is_encrypted"]:
        safety_score += 30
    if protocol_report["valid_protocol"]:
        safety_score += 20

    if safety_score >= 80:
        risk_level = "Safe"
    elif safety_score >= 60:
        risk_level = "Low Risk"
    elif safety_score >= 40:
        risk_level = "Suspicious"
    else:
        risk_level = "Dangerous"

    scan_report = {
        "status": "success",
        "url": url,
        "safety_score": safety_score,
        "risk_level": risk_level,
        "url_information": url_info,
        "dns_report": dns_report,
        "protocol_report": protocol_report
    }

    return scan_report
