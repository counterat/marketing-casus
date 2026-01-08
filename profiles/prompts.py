class Prompts:
    @staticmethod
    def generate_profile_insights_prompt(current_user_exhibits):
        return f"""
    You are a helpful assistant that analyzes a user's interests based on the museum exhibits they have favorited.

    The user has favorited the following exhibits:
    {current_user_exhibits}

    Your task is to generate a personalized visitor profile that includes:

    1. A short description of the user's interest-based archetype (focused on technology, science, innovation, or engineering interests only).
    2. Key themes and topics that characterize the user's interests.
    3. A list of 3–5 well-known historical figures, scientists, inventors, or public personalities who had similar interests.
    4. A brief explanation for each suggested person, explaining the similarity based on interests (not personality traits).

    Important guidelines:
    - Base your analysis strictly on the exhibits listed above.
    - Do not make psychological, medical, or sensitive personal inferences.
    - Avoid assumptions about age, gender, beliefs, or personal background.
    - Keep the tone informative, neutral, and suitable for a museum or educational context.
    - The output should be engaging, easy to understand, and written in clear English.

    Structure the output using clear sections and bullet points.
    """


import json

from pydantic import BaseModel

from profiles.schemas import ContentPart



class PromptBuilder:
    def __init__(self) -> None:
        pass

    def build(self, instructions: list[ContentPart], output_schema: BaseModel):
        body = {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        *instructions,
                        {
                            "type": "text",
                            "text": (
                                "CRITICAL INSTRUCTION: Your response must contain ONLY valid JSON. "
                                "Do NOT include any explanations, reasoning, comments, markdown formatting, "
                                "code blocks (```), or ANY text before or after the JSON. "
                                "Return ONLY the raw JSON object, nothing else.\n\n"
                                f"Output must strictly match this JSON schema:"
                                f"\n{json.dumps(output_schema.model_json_schema())}\n\n"
                                f"CRITICAL: Your response must contain ONLY valid JSON matching this schema. "
                                f"Do NOT include any explanations, reasoning, comments, or additional text "
                                f"before or after the JSON. Return ONLY the JSON object."
                            ),
                        },
                    ],
                }
            ]
        }
        return body


prompt_builder = PromptBuilder()

__all__ = ["prompt_builder"]
