class BaseProvider:
    name = "base"

    def collect(self, target: str):
        raise NotImplementedError

    def normalize(self, raw_data):
        return raw_data
