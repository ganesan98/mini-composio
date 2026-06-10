class BaseConnector:

    def execute(self, action, **kwargs):
        raise NotImplementedError(
            "Connector must implement execute()"
        )