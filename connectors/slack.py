from connectors.base import BaseConnector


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

    def send_message(self, channel=None, message=None, **kwargs):

        return {
            "channel": channel,
            "message": message,
            "status": "sent"
        }