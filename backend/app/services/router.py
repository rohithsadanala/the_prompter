import re


class PromptRouter:
    def __init__(self):
        # Keywords that suggest a simple task
        self.simple_keywords = ["fix", "grammar", "spelling", "rewrite", "summarize", "shorten"]

        # Keywords that suggest a complex reasoning task
        self.complex_keywords = ["code", "script", "function", "api", "json", "architecture", "step-by-step", "explain"]

    def analyze_complexity(self, prompt: str) -> str:
        """
        Determines if a prompt is 'simple' (Lightweight) or 'complex' (Advanced).
        """
        prompt_lower = prompt.lower()

        # 1. Check length (Short prompts are usually simple)
        if len(prompt.split()) < 10:
            return "simple"

        # 2. Check for Complex Keywords
        for word in self.complex_keywords:
            if word in prompt_lower:
                return "complex"

        # 3. Check for Simple Keywords
        for word in self.simple_keywords:
            if word in prompt_lower:
                return "simple"

        # 4. Default fallback
        return "complex"


router = PromptRouter()