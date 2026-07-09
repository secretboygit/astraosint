import whois
from providers.base.provider import BaseProvider


class WhoisProvider(BaseProvider):
    name = "whois"

    def collect(self, target: str):
        try:
            w = whois.whois(target)

            return {
                "domain_name": w.domain_name,
                "registrar": w.registrar,
                "creation_date": w.creation_date,
                "expiration_date": w.expiration_date,
                "emails": w.emails,
                "name_servers": w.name_servers,
                "org": getattr(w, "org", None),
                "country": getattr(w, "country", None),
            }
        except Exception as e:
            return {"error": str(e)}
