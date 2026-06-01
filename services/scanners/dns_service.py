import ipaddress
import socket


def resolve_domain_ip(domain_name):
    try:
        resolved_ip = socket.gethostbyname(domain_name)
        parsed_ip = ipaddress.ip_address(resolved_ip)
        ip_classification = "unknown"
        ip_version_label = "unknown"
        ip_max_prefix_length = 0
        if parsed_ip.is_global:
            ip_classification = "global"
        elif parsed_ip.is_link_local:
            ip_classification = "link_local"
        elif parsed_ip.is_loopback:
            ip_classification = "loopback"
        elif parsed_ip.is_multicast:
            ip_classification = "multicast"
        elif parsed_ip.is_private:
            ip_classification = "private"
        elif parsed_ip.is_reserved:
            ip_classification = "reserved"
        elif parsed_ip.is_unspecified:
            ip_classification = "unspecified"

        if parsed_ip.version == 4:
            ip_version_label = "IPV4"
            ip_max_prefix_length = 32
        elif parsed_ip.version == 6:
            ip_version_label = "IPV6"
            ip_max_prefix_length = 128
        return {
            "DNS_status": True,
            "IP_address": resolved_ip,
            "IP_classification": ip_classification,
            "IP_version": ip_version_label,
            "IP_max_prefixlen": ip_max_prefix_length
        }

    except (socket.gaierror, socket.herror) as e:
        return {
            "DNS_status": False,
            "error_type": type(e).__name__,
            "error": str(e)
        }

