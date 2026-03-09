import openai
import json
from agent.prompts import SYSTEM_PROMPT
from agent.tools import handle_tool

async def run_agent(text, lang):

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":text}
        ]
    )

    data = json.loads(response.choices[0].message.content)

    return handle_tool(data)
