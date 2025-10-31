import readline
from strands import Agent
from strands.models import BedrockModel
import boto3
# Add imports

session_us_west_2 = boto3.Session(region_name="us-west-2")

claude_model = BedrockModel(
    model_id="anthropic.claude-3-5-haiku-20241022-v1:0", boto_session=session_us_west_2
)

ORCHESTRATOR_SYSTEM_PROMPT = """

"""

orchestrator_agent = Agent(
    model=claude_model,
    system_prompt=ORCHESTRATOR_SYSTEM_PROMPT,
    tools = [ADD_TOOLS]
)

if __name__ == "__main__":
    print("Welcome to AWS Manager. Type 'exit' to quit or press Ctrl+C.")
    try:
        while True:
            try:
                query = input("Enter your prompt: ")
                if query.lower() == "exit":
                    print("Exiting AWS Manager. Goodbye!")
                    break
                result = orchestrator_agent(query)
                print("Response:", result)
            except Exception as e:
                print(f"An error occurred: {e}")
    except KeyboardInterrupt:
        print("\nReceived keyboard interrupt. Exiting AWS Manager. Goodbye!")