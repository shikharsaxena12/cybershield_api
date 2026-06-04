import geoip2.database
from urllib.parse import urlparse
import socket
from fastapi import HTTPException


def get_ip_info(url: str):
    try:
        parsed_url = urlparse(url)
        domain_name = parsed_url.hostname
        if domain_name:
            ip_address = socket.gethostbyname(domain_name)

            # Use context managers so readers auto-close
            with geoip2.database.Reader("../data/GeoLite2-City.mmdb") as city_reader, \
                 geoip2.database.Reader("../data/GeoLite2-Country.mmdb") as country_reader, \
                 geoip2.database.Reader("../data/GeoLite2-ASN.mmdb") as ASN_reader:

                city_response = city_reader.city(ip_address)
                country_response = country_reader.country(ip_address)
                asn_response = ASN_reader.asn(ip_address)

                return {
                    "ip": ip_address,
                    "country": {
                        "name": country_response.country.name or "Unknown",
                        "iso_code": country_response.country.iso_code or "Unknown",
                    },
                    "city": {
                        "name": city_response.city.name or "Unknown",
                        "continent": city_response.continent.name or "Unknown",
                        "subdivision": city_response.subdivisions.most_specific.name or "Unknown",
                        "latitude": city_response.location.latitude,
                        "longitude": city_response.location.longitude,
                        "timezone": city_response.location.time_zone or "Unknown",
                        "postal_code": city_response.postal.code or "N/A",
                    },
                    "asn": {
                        "number": asn_response.autonomous_system_number,
                        "organization": asn_response.autonomous_system_organization,
                        "network": asn_response.network,
                    }
                }
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
