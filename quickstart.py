import anthropic
import time
from dotenv import load_dotenv
load_dotenv()
client = anthropic.Anthropic()
response_one = client.messages.create(
    model = 'claude-haiku-4-5',
    max_tokens = 1000,
    messages = [
        {'role': 'user', 'content': 'How should I structure my morning?'}
    ]
)
response_two = client.messages.create(
    model = 'claude-haiku-4-5',
    max_tokens = 1000,
    messages = [
        {'role': 'user', 'content': 'You are a focus coach who specializes in helping people with overstimulation. Be specific and practical. Don\'t use motivational fluff.'}
    ]
)
print(response_one.content[0].text)
print('End of first response')
print(response_two.content[0].text)