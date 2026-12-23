import logging
import warnings

# Hide harmless warnings
warnings.filterwarnings("ignore", category=FutureWarning)
logging.getLogger("google_genai").setLevel(logging.ERROR)

from google import genai
from pydantic import BaseModel

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()


# The shape of the answer we want: one text field called "rewrite"
class Rewrite(BaseModel):
    rewrite: str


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


if __name__ == "__main__":
    print(rewrite_bullet(
        "Trained 150+ students in Python, SQL, Excel, Power BI, Tableau and machine learning fundamentals.",
        "Data analyst: SQL, Power BI, clear communication",
    ))