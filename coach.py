from pathlib import Path
from dotenv import load_dotenv
import anthropic
load_dotenv()

class CoachClient:
   def __init__(self, client=None, prompt=None, model='claude-haiku-4-5'):
      self.client = client if client is not None else anthropic.Anthropic()
      self.prompt = prompt if prompt is not None else Path('prompts/coach_v1.txt').read_text()
      self.model = model
   def respond(self, user_message:str) -> str:
      with self.client.messages.stream(
         model=self.model,
         max_tokens=1024,
         system=self.prompt,
         messages=[{
            'role': 'user', 'content': user_message
         }]  
      ) as stream:
            for chunk in stream.text_stream:
                yield chunk
      
      