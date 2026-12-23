import logging
import warnings

# Hide harmless warnings
warnings.filterwarnings("ignore", category=FutureWarning)
logging.getLogger("google_genai").setLevel(logging.ERROR)

from google import genai
from pydantic import BaseModel

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()


# Shape of the first answer: one bullet
class Rewrite(BaseModel):
    rewrite: str


# Shape of the second answer: a list of made-up claims
class Flags(BaseModel):
    flags: list[str]


# Call 1: improve the bullet
def rewrite_bullet(bullet, job):
    prompt = f"""Improve this resume bullet for the job.

Do:
- Start with a strong, accurate action verb.
- Put what matters most for this job first.
- Make the wording clear and professional.

Do not:
- Add any number, tool, result or bigger role that is not in the original.
- Remove any number, tool or detail.
- Force in words from the job if they sound unnatural.

Example
Bullet: Helped students fix their Python code and answered their questions.
Job: Technical trainer
Rewrite: Supported students by debugging their Python code and answering their questions.

Bullet: {bullet}
Job: {job}"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Rewrite.model_json_schema(),
        },
    )
    return Rewrite.model_validate_json(response.text).rewrite


# Call 2: find made-up claims
def llm_check(original, rewrite):
    prompt = f"""Compare the rewrite with the original resume bullet.
List every claim in the rewrite that the original does not support.

- Copy the exact words from the rewrite.
- Look for new numbers, tools, results, qualities and bigger roles.
- Rewording with the same meaning is fine. Do not list it.
- If everything is supported, return an empty list.

Original: {original}
Rewrite: {rewrite}"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Flags.model_json_schema(),
        },
    )
    return Flags.model_validate_json(response.text).flags


if __name__ == "__main__":
    original = "Created a to-do app with JavaScript."
    print(llm_check(original, "Created and deployed a to-do app with JavaScript."))