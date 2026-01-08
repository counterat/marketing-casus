import json
import os
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

from profiles.schemas import ProfileInsightsResponse

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
)

def generate_profile_insights(prompt) -> ProfileInsightsResponse:
    """
    Generate profile insights from a prompt string.
    
    Args:
        prompt: String prompt or prompt structure
        
    Returns:
        ProfileInsightsResponse: Validated response from OpenAI
    """
    attempts = 0
    retries = 3
    for attempt in range(retries):
        attempts += 1
        try:
            # Ensure prompt is a string
            if isinstance(prompt, str):
                prompt_text = prompt
            elif isinstance(prompt, list):
                # Handle list of content parts
                prompt_text = "\n".join([
                    item.get("text", str(item)) if isinstance(item, dict) else str(item)
                    for item in prompt
                ])
            else:
                prompt_text = str(prompt)
            
            # Get JSON schema for structured output
            json_schema = ProfileInsightsResponse.model_json_schema()
            
            # Add schema instruction to prompt
            full_prompt = f"""{prompt_text}

IMPORTANT: Respond with ONLY valid JSON matching this schema:
{json.dumps(json_schema, indent=2)}

Do NOT include any markdown, explanations, or text before/after the JSON. Return ONLY the JSON object."""
            
            response = client.chat.completions.create(
                model="gpt-4o",  # Use valid OpenAI model
                messages=[
                    {
                        "role": "system",
                        "content": full_prompt
                    }
                ],
                response_format={"type": "json_object"},  # Request JSON response
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            print(f"Response content: {content}")
            
            # Extract JSON from response
            cleaned_raw = _extract_json(content)
            return ProfileInsightsResponse.model_validate(cleaned_raw)
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"Error generating profile insights (attempt {attempt + 1}/{retries}): {e}")
            if attempt == retries - 1:
                raise e

def _extract_json(text: str):
        """
        Extracts and parses the first valid JSON object from a string.
        Removes extra comments, explanations, and surrounding text.
        Returns a Python object (dict or list).
        """
        try:
            # Find the first { and the last } (for JSON objects)
            match = re.search(r"\{.*\}", text, re.DOTALL)
            if match:
                return json.loads(match.group(0))

            # Find [ ... ] (for JSON arrays)
            match = re.search(r"\[.*\]", text, re.DOTALL)
            if match:
                return json.loads(match.group(0))

            raise ValueError("JSON not found in text")

        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse JSON: {e}\nText was:\n{text}") from e
