from registry import ConnectorRegistry


registry = ConnectorRegistry()


def run(tool, **kwargs):

    try:

        connector_name, action = tool.split(".")

        connector = registry.get_connector(
            connector_name
        )

        return connector.execute(
            action,
            **kwargs
        )

    except Exception as e:

        return {
            "error": str(e)
        }