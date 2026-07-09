import dns.resolver
from providers.base.provider import BaseProvider


class DNSProvider(BaseProvider):
    name = "dns"

    def collect(self, target: str):
        records = {}
        resolver = dns.resolver.Resolver()
        resolver.lifetime = 3
        resolver.timeout = 3

        for record_type in ["A", "AAAA", "MX", "NS", "TXT"]:
            try:
                answers = resolver.resolve(target, record_type)
                records[record_type] = [str(r) for r in answers]
            except Exception as e:
                records[record_type] = {"error": str(e)}

        return records
