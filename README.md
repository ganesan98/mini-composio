# Mini Composio

A lightweight connector framework inspired by Composio that provides a unified interface for interacting with multiple services through a common execution flow.

## Features

* Connector-based architecture
* Generic tool execution interface
* Connector Registry for managing connectors
* Action Registry for managing connector actions
* Real GitHub API integration
* Real Weather API integration
* Extensible design for adding new connectors and actions

---

## Architecture

```text
Request
   ↓
Tool Runner
   ↓
Connector Registry
   ↓
Connector
   ↓
Action Registry
   ↓
Action
   ↓
Result
```

### Components

#### BaseConnector

Defines a common contract for all connectors.

#### Connector Registry

Maintains registered connectors and returns the appropriate connector instance based on the connector name.

#### Tool Runner

Parses tool strings, retrieves the appropriate connector from the registry, and delegates execution.

#### Connectors

Each connector encapsulates service-specific logic while exposing a common execute() interface.

---

## Current Connectors

### GitHub Connector

Actions:

* list_repos(username)
* get_user(username)
* repo_count(username)

Uses the GitHub REST API to retrieve repository and user information.

### Weather Connector

Actions:

* current_weather(city)

Uses the Open-Meteo API to retrieve live weather information.

### Slack Connector

Actions:

* send_message(channel, message)

Currently implemented as a mock connector for demonstrating extensibility.

---

## Example Usage

```python
from tool_runner import run

print(
    run(
        "github.list_repos",
        username="ganesan98"
    )
)

print(
    run(
        "github.get_user",
        username="ganesan98"
    )
)

print(
    run(
        "weather.current_weather",
        city="Chennai"
    )
)

print(
    run(
        "slack.send_message",
        channel="general",
        message="Hello Team"
    )
)
```

---

## Project Structure

```text
mini-composio/
│
├── connectors/
│   ├── __init__.py
│   ├── base.py
│   ├── github.py
│   ├── weather.py
│   └── slack.py
│
├── registry.py
├── tool_runner.py
├── main.py
└── README.md
```

---

## Design Principles

* Separation of Concerns
* Extensibility
* Reusability
* Unified Execution Interface
* Connector Abstraction

---

## Future Improvements

* Enhanced error handling
* Additional connector actions
* Dynamic connector registration
* API authentication support
* Logging and monitoring
* Configuration management

```
```
