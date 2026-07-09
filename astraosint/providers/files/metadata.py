import subprocess
from providers.base.provider import BaseProvider


class MetadataProvider(BaseProvider):
    name = "metadata"

    def collect(self, file_path: str):
        try:
            result = subprocess.run(
                ["exiftool", file_path],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                return {"error": result.stderr.strip() or "ExifTool failed"}

            data = {}
            for line in result.stdout.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    data[key.strip()] = value.strip()

            return data

        except Exception as e:
            return {"error": str(e)}
