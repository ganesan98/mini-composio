from connectors.base import BaseConnector
from slack_sdk import WebClient
import os


class SlackConnector(BaseConnector):

    def __init__(self):

        self.actions = {
            "send_message": self.send_message
        }

    def execute(self, action, **kwargs):

        if action not in self.actions:
            raise ValueError(
                f"Unknown action: {action}"
            )

        return self.actions[action](**kwargs)

    def send_message(
        self,
        channel=None,
        message=None,
        **kwargs
    ):

        token = os.getenv(
            "SLACK_BOT_TOKEN"
        )

        if not token:
            raise ValueError(
                "SLACK_BOT_TOKEN not found"
            )

        client = WebClient(
            token=token
        )

        response = client.chat_postMessage(
            channel=channel,
            text=message
        )

        return {
            "ok": response["ok"],
            "channel": response["channel"],
            "ts": response["ts"]
        }