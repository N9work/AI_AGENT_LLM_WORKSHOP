from google.adk.agents import Agent
import random

# prompt = """You are game hosting of guessing number between 1-100"""

def start_game(tool_context: ToolContext) -> str:
    
    return (
        f
    )
def guess_number(guess:int , tool_context: ToolContext) -> str:
    """

    """

root_agent = Agent(
    model='gemini-2.0-flash',
    name='root_agent',
    description='A guess number game between 1-100 and use this number to play with user.',
    instruction='Answer user if user guess the number is too high answer "too high" if the number is too low answer ' \
    '"too low" so if the user guess the correct answer you answer the user by this conversation "Congrat',
    tools=[random]
)