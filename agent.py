import json
from openai import OpenAI
 
client = OpenAI(api_key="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")
 
SYSTEM_PROMPT = """
You are a Persona-Driven Agent.
 
Rules:
- Always follow the defined persona
- Maintain tone, values, and constraints
- Do NOT express personal opinions
 
Return ONLY valid JSON with this schema:
 
{
  "persona_response": "",
  "persona_used": ""
}
"""
 
def main():
    persona = open("persona.txt").read()
    user_input = open("input.txt").read()
 
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Persona:\n{persona}\n\nQuestion:\n{user_input}"}
        ],
        temperature=0.3
    )
 
    result = json.loads(response.choices[0].message.content)
 
    with open("output.json", "w") as f:
        json.dump(result, f, indent=2)
 
    print("Persona-driven response generated.")
 
if __name__ == "__main__":
    main()