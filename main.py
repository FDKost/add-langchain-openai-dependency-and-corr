from agent import Agent

def main():
    """
    Entry point for the AI agent demo.
    """
    agent = Agent()
    prompt = "Hello, how are you?"
    print(f"Prompt: {prompt}")
    response = agent.ask(prompt)
    print(f"Response: {response}")

if __name__ == "__main__":
    main()
