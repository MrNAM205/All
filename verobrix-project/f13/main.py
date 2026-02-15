# file: f13/main.py
print("Starting main.py")
from agent.loop import AgentLoop
from config.loader import load_config


def main() -> None:
    """
    Entry point for the F13 autonomous agent.
    Initializes configuration and starts the main agent loop.
    """
    config = load_config()
    loop = AgentLoop(config=config)
    loop.run()


if __name__ == "__main__":
    main()