import re

class IntentClassifier:
    @staticmethod
    def detect_intent(prompt: str) -> str:
        prompt_lower = prompt.lower()
        if any(kw in prompt_lower for kw in ["calculate", "math", "+", "-", "*", "/", "solve"]):
            return "calculator"
        elif any(kw in prompt_lower for kw in ["convert", "unit", "to", "km to", "kg to"]):
            return "unit_converter"
        elif any(kw in prompt_lower for kw in ["date", "time", "calendar", "day", "today"]):
            return "calendar"
        elif any(kw in prompt_lower for kw in ["remember", "store this", "my name is", "i like"]):
            return "memory_store"
        elif any(kw in prompt_lower for kw in ["code", "debug", "python", "function", "script", "java", "c++"]):
            return "coding"
        return "general"
