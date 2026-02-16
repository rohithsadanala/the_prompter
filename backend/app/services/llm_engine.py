import os
import requests
from dotenv import load_dotenv

load_dotenv()


class LLMEngine:
    def __init__(self):
        self.api_token = os.getenv("HUGGINGFACE_API_KEY")
        self.api_url = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.3"
        self.headers = {"Authorization": f"Bearer {self.api_token}"}

    def _query(self, payload):
        """Sends raw request to Hugging Face API"""
        response = requests.post(self.api_url, headers=self.headers, json=payload)
        return response.json()

    def process_prompt(self, user_prompt: str, complexity: str):
        if complexity == "simple":
            return self._simple_rewrite(user_prompt)
        else:
            return self._advanced_rewrite(user_prompt)

    def _simple_rewrite(self, prompt: str):
        # System instruction for basic grammar/clarity
        system_prompt = "You are a helpful editor. Rewrite the following prompt to be clear, concise, and grammatically correct. Do not change the meaning. Output ONLY the rewritten prompt."

        # Mistral format: <s>[INST] Instruction \n Input [/INST]
        full_input = f"<s>[INST] {system_prompt} \n\n User Input: {prompt} [/INST]"

        try:
            output = self._query({
                "inputs": full_input,
                "parameters": {"max_new_tokens": 150, "temperature": 0.3, "return_full_text": False}
            })

            # Extract text from HF response list
            generated_text = output[0]['generated_text'] if isinstance(output, list) else output.get('generated_text',
                                                                                                     '')

            return {
                "refined_text": generated_text.strip(),
                "model_used": "mistral-7b-instruct-v0.3",
                "complexity": "simple"
            }
        except Exception as e:
            return {"refined_text": f"Error: {str(e)}", "model_used": "error", "complexity": "simple"}

    def _advanced_rewrite(self, prompt: str):
        # System instruction for structural optimization
        system_prompt = """You are an Expert Prompt Engineer. Optimize the following prompt for an LLM.
        1. Assign a clear Persona (e.g., 'Act as...').
        2. Add Step-by-Step instructions.
        3. Define the Output Format (e.g., Markdown, JSON).
        4. Remove ambiguity.

        Output ONLY the optimized prompt."""

        full_input = f"<s>[INST] {system_prompt} \n\n User Input: {prompt} [/INST]"

        try:
            output = self._query({
                "inputs": full_input,
                "parameters": {"max_new_tokens": 500, "temperature": 0.7, "return_full_text": False}
            })

            generated_text = output[0]['generated_text'] if isinstance(output, list) else output.get('generated_text',
                                                                                                     '')

            return {
                "refined_text": generated_text.strip(),
                "model_used": "mistral-7b-instruct-v0.3",
                "complexity": "complex"
            }
        except Exception as e:
            return {"refined_text": f"Error: {str(e)}", "model_used": "error", "complexity": "complex"}


llm_engine = LLMEngine()