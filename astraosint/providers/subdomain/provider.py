import requests
from providers.base.provider import BaseProvider

class SubdomainProvider(BaseProvider):
    name = "subdomain"

    def collect(self, target: str):
        try:
            url = f"https://crt.sh/?q=%25.{target}&output=json"
            r = requests.get(url, timeout=10)

            data = r.json()
            subdomains = set()

            for entry in data:
                name = entry.get("name_value", "")
                for sub in name.split("\n"):
                    if target in sub:
                        subdomains.add(sub.strip())

            return list(subdomains)

        except Exception as e:
            return {"error": str(e)}
