from langchain_openai import ChatOpenAI

class Agent:
    """
    A simple AI agent that uses the ChatOpenAI model from langchain-openai.
    It is configured to communicate with LM Studio running locally.
    """

    def __init__(self):
        """
        Initializes the ChatOpenAI instance with the LM Studio endpoint.
        """
        self.llm = ChatOpenAI(
            base_url="http://localhost:1234/v1",
            api_key="lm-studio"  # LM Studio does not require a real API key
        )

    def ask(self, prompt: str) -> str:
        """
        Sends a prompt to the LLM and returns the response.

        Args:
            prompt (str): The input prompt to send to the model.

        Returns:
            str: The model's response as a string.
        """
        # The ChatOpenAI model uses the `invoke` method to send a prompt.
        response = self.llm.invoke(prompt)
        # The response is a ChatResult; extract the content from the first message.
        return response.choices[0].message.content.strip()
