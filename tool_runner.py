from registry import ConnectorRegistry


registry = ConnectorRegistry()


def run(tool, **kwargs):

    connector_name, action = tool.split(".")

    connector = registry.get_connector(
        connector_name
    )

    return connector.execute(
        action,
        **kwargs
    )