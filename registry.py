from connectors.github import GithubConnector
from connectors.weather import WeatherConnector
from connectors.slack import SlackConnector

class ConnectorRegistry:

    def __init__(self):

        self.connectors = {
            "github": GithubConnector(),
            "weather": WeatherConnector(),
            "slack": SlackConnector()
        }

    def get_connector(self, name):

        if name not in self.connectors:
            raise ValueError(
                f"Connector '{name}' not found"
            )

        return self.connectors[name]