import ssl
import socket
from datetime import datetime,timezone
from urllib.parse import urlparse
def ssl_cerification_report(url:str):
    parsed=urlparse(url)
    hostname=parsed.hostname
    context=ssl.create_default_context()
    with socket.create_connection((hostname,443),timeout=5)as sock:
       with context.wrap_socket(sock,server_hostname=hostname)as secure_sock:
            cert_dict=secure_sock.getpeercert()
            def normalize_cert(cert_dict):
                def flatten_name(name_list):
                    # name_list is like ((('commonName', 'chatgpt.com'),),)
                    flat = {}
                    for group in name_list:
                        for item in group:
                            key, value = item
                            flat[key] = value
                    return flat

                def flatten_issuer(issuer_list):
                    # issuer_list is like ((('countryName','US'),), (('organizationName','Google Trust Services'),), ...)
                    flat = {}
                    for group in issuer_list:
                        for item in group:
                            key, value = item
                            flat[key] = value
                    return flat
                def normalize_san(subject_alt_name):
                    san_entries = []
                    for entry_type, entry_value in subject_alt_name:
                        san_entries.append({
                            "type": entry_type,
                            "value": entry_value
                        })
                    return san_entries
                issuer=flatten_issuer(cert_dict["issuer"])
                subject=flatten_name(cert_dict["subject"])
                expire_time=datetime.strptime(cert_dict["notAfter"],"%b %d %H:%M:%S %Y %Z")
                valid_from_time=datetime.strptime(cert_dict["notBefore"],"%b %d %H:%M:%S %Y %Z")
                current_time=datetime.now(timezone.utc).replace(tzinfo=None)
                subject_alt_names=normalize_san(cert_dict.get("subjectAltName", ()))
                return {
                    "ssl_status": True,

                    "certificate_health": (
                        "Expired"
                        if current_time > expire_time
                        else "Expiring Soon"
                        if (expire_time - current_time).days < 15
                        else "Healthy"
                    ),

                    "issued_to": subject.get("commonName"),

                    "issuer": issuer.get("organizationName"),

                    "country_name": issuer.get("countryName"),

                    "issuer_details": issuer,

                    "version": cert_dict.get("version"),

                    "serial_number": cert_dict.get("serialNumber"),

                    "valid_from_time": valid_from_time,

                    "expiry_time": expire_time,

                    "days_remaining": (expire_time - current_time).days,

                    "is_expired": current_time > expire_time,

                    "subject_alt_names": subject_alt_names,

                    "ocsp_urls": cert_dict.get("OCSP", ()),

                    "ca_issuers_urls": cert_dict.get("caIssuers", ()),

                    "crl_distribution_points": cert_dict.get("crlDistributionPoints",())
                }
    return normalize_cert(cert_dict)

ssl_cerification=ssl_cerification_report("https://www.youtube.com/watch?v=DRSpvWwD2lU")
print(ssl_cerification)
