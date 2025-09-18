"""
OpenAI LLM Client Module
Handles communication with OpenAI's GPT models for response generation
"""

from openai import OpenAI
from src.core.config import OPENAI_API_KEY, LLM_MODEL, MAX_TOKENS, TEMPERATURE, SYSTEM_PROMPT
from src.core.prompts import RAG_SYSTEM_PROMPT, RAG_USER_PROMPT_TEMPLATE, LLM_ERROR, API_KEY_ERROR

class OpenAIClient:
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError(API_KEY_ERROR)
        
        self.client = OpenAI(api_key=OPENAI_API_KEY)
    
    def generate_response(self, query: str, context: str) -> str:
        """Generate a response using the LLM with RAG context"""
        
        prompt = RAG_USER_PROMPT_TEMPLATE.format(context=context, query=query)

        try:
            response = self.client.chat.completions.create(
                model=LLM_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=MAX_TOKENS,
                temperature=TEMPERATURE
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return LLM_ERROR
