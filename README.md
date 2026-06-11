Developed by Ganesan S

# Mini Composio

A lightweight connector framework inspired by Composio that provides a unified interface for interacting with multiple external services through a common execution flow.

---

## Overview

The goal of this project is to demonstrate how different services can be integrated behind a common abstraction layer.

Instead of writing service-specific code throughout the application, all interactions are routed through a connector framework.

Current integrations include:

* GitHub (Real API)
* Open-Meteo Weather (Real API)
* Slack (Real API)

---

## Architecture

```text
User Request
     ↓
Tool Runner
     ↓
Connector Registry
     ↓
Connector
     ↓
Action Registry
     ↓
External API
     ↓
Response
```

---

## Components

### BaseConnector

Defines a common interface for all connectors.

Every connector implements:

```python
execute(action, **kwargs)
```

This ensures all connectors can be used uniformly by the framework.

---

### Connector Registry

Maintains and returns connector instances.

Example:

```python
registry.get_connector("github")
```

The registry allows new connectors to be added without modifying the execution flow.

---

### Tool Runner

Acts as the entry point to the framework.

Example:

```python
run(
    "github.get_user",
    username="ganesan98"
)
```

Responsibilities:

* Parse tool string
* Resolve connector
* Execute action
* Handle framework-level errors

---

### Action Registry

Each connector maintains its own action registry.

Example:

```python
self.actions = {
    "list_repos": self.list_repos,
    "get_user": self.get_user,
    "repo_count": self.repo_count
}
```

Benefits:

* Easy extensibility
* Avoids large if-elif chains
* New actions can be added without changing execution logic

---

## Current Connectors

### GitHub Connector

Uses the GitHub REST API.

Actions:

#### list_repos

Returns repositories for a given GitHub user.

Example:

```python
run(
    "github.list_repos",
    username="ganesan98"
)
```

#### get_user

Returns user profile information.

Example:

```python
run(
    "github.get_user",
    username="ganesan98"
)
```

#### repo_count

Returns the number of repositories for a user.

Example:

```python
run(
    "github.repo_count",
    username="ganesan98"
)
```

---

### Weather Connector

Uses the Open-Meteo API.

Actions:

#### current_weather

Returns current weather information for a city.

Example:

```python
run(
    "weather.current_weather",
    city="Chennai"
)
```

Example Response:

```python
{
    "city": "Chennai",
    "temperature": 35.6,
    "windspeed": 3.5
}
```

---

### Slack Connector

Uses Slack Bot API.

Actions:

#### send_message

Sends a message to a Slack channel.

Example:

```python
run(
    "slack.send_message",
    channel="mini-composio-test",
    message="Hello from Mini Composio 🚀"
)
```

Example Response:

```python
{
    "ok": True,
    "channel": "C0B9TNSDZTL",
    "ts": "1781160253.635689"
}
```

---

## Error Handling

Framework-level error handling is implemented inside the Tool Runner.

Example:

```python
run("github.invalid_action")
```

Response:

```python
{
    "error": "Unknown action: invalid_action"
}
```

This prevents the application from crashing and provides consistent error responses.

---

## Environment Variables

Secrets are managed using a `.env` file.

Example:

```env
SLACK_BOT_TOKEN=your_slack_bot_token
```

Loaded using:

```python
from dotenv import load_dotenv

load_dotenv()
```

Benefits:

* No hardcoded secrets
* Safer source control usage
* Easier configuration management

---

## Project Structure

```text
mini-composio/
│
├── connectors/
│   ├── base.py
│   ├── github.py
│   ├── weather.py
│   └── slack.py
│
├── registry.py
├── tool_runner.py
├── main.py
├── README.md
├── .env
└── .gitignore
```

---

## Example Usage

```python
print(
    run(
        "github.list_repos",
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
        channel="mini-composio-test",
        message="Hello from Mini Composio 🚀"
    )
)
```

---

## Design Principles

* Abstraction
* Extensibility
* Separation of Concerns
* Reusability
* Unified Connector Interface

---

## Future Improvements

* Dynamic connector registration
* Additional Slack actions
* Additional Weather actions
* Logging and monitoring
* Authentication support for more services
* Unit testing

---

## Summary

Mini Composio demonstrates how multiple external services can be integrated behind a common framework using connectors, registries, and action-based execution.

The framework currently supports GitHub, Weather, and Slack integrations while maintaining a unified execution interface that can be extended with additional connectors in the future.
