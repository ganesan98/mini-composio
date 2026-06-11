from dotenv import load_dotenv

load_dotenv()

from tool_runner import run

print(
    run(
        "github.hello"
    )
)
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
print(
    run(
        "github.get_user",
        username="ganesan98"
    )
)
print(
    run(
        "github.repo_count",
        username="ganesan98"
    )
)
