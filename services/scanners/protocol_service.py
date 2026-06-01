from app.config.settings import secure_protocols, supported_protocols


def analyze_protocol(scheme):
    return {
        "valid_protocol": scheme in supported_protocols,
        "protocol": scheme,
        "is_encrypted": scheme in secure_protocols
    }

