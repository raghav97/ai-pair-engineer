from prompt import SYSTEM_PROMPT
import openai

# If using OpenAI API, set key in environment
# export OPENAI_API_KEY="your-key"

client = openai.OpenAI()

def review_code(code: str):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": code}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.3
    )

    output = response.choices[0].message.content

    # naive parsing (simple prototype)
    sections = {
        "design_review": "",
        "tests": "",
        "refactor": "",
        "risks": "",
        "positives": ""
    }

    current = None

    for line in output.split("\n"):
        line_lower = line.lower()
        if "design review" in line_lower:
            current = "design_review"
        elif "test" in line_lower:
            current = "tests"
        elif "refactor" in line_lower:
            current = "refactor"
        elif "risk" in line_lower:
            current = "risks"
        elif "positive" in line_lower:
            current = "positives"
        elif current:
            sections[current] += line + "\n"

    return sections