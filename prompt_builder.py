import json
import os
from typing import Dict, List, Any

class PromptBuilder:
    def __init__(self, prompts_dir: str):
        self.prompts_dir = prompts_dir
        self.system_prompts = self._load_json("system_prompts.json")
        self.few_shot_examples = self._load_json("few_shot_examples.json")
        self.output_schemas = self._load_json("output_schemas.json")

    def _load_json(self, filename: str) -> Dict[str, Any]:
        path = os.path.join(self.prompts_dir, filename)
        if os.path.exists(path):
            try:
                with open(path, 'r') as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def build_system_prompt(self, category: str, context: str) -> str:
        instruction = self.system_prompts.get(category, self.system_prompts.get("general", ""))
        examples = self.few_shot_examples.get(category, [])
        schema = self.output_schemas.get(category, "")

        prompt = f"{instruction}\n\n"
        
        if context:
            prompt += f"### RELEVANT KNOWLEDGE BASE CONTEXT:\n{context}\n\n"
        
        if examples:
            prompt += "### FEW-SHOT EXAMPLES:\n"
            for ex in examples:
                prompt += f"User: {ex['query']}\nAssistant: {ex['response']}\n\n"
        
        if schema:
            prompt += f"### MANDATORY OUTPUT FORMAT:\nYou must respond in JSON format following this schema: {schema}\n\n"
            
        prompt += (
            "Instructions for reasoning:\n"
            "1. Break down your logic step-by-step in the 'thought' field.\n"
            "2. Ensure the final response is valid JSON and strictly follows the schema."
        )
        
        return prompt