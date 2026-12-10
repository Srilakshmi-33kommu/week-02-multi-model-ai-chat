"""Interactive command-line chat with explicit provider selection."""
from providers import get_provider, ProviderError
from chat_manager import Conversation

def main():
    print("Multi-model AI Chat Backend")
    print("Providers: mock, openai, gemini")
    provider_name = input("Choose provider: ").strip().lower()
    try:
        provider = get_provider(provider_name)
    except ProviderError as exc:
        print(f"Error: {exc}")
        return

    try:
        provider.validate_config()
    except ProviderError as exc:
        print(f"Configuration error: {exc}")
        return

    conversation = Conversation()
    print("Type /exit to quit.")
    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if message.strip().lower() == "/exit":
            print("Goodbye!")
            break
        if not message.strip():
            print("Assistant: Please enter a message.")
            continue
        try:
            result = provider.send(message)
            conversation.add("user", message)
            conversation.add("assistant", result)
            print(f"Assistant: {result}")
        except ProviderError as exc:
            print(f"Assistant error: {exc}")

if __name__ == "__main__":
    main()
