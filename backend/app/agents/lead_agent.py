from google import genai
from google.genai import types
from sqlalchemy.orm import Session

from app.core.config import settings
from app.tools.lead_tools import create_lead_tool


client = genai.Client(api_key=settings.GEMINI_API_KEY)

MODEL = "gemini-3.5-flash"


def run_lead_agent(message: str, db: Session):

    tool = types.Tool(
        function_declarations=[
            types.FunctionDeclaration(
                name="create_lead",
                description=(
                    "Creates and saves a customer lead in the database. "
                    "Use only when the user explicitly requests saving a lead."
                ),
                parameters=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "name": types.Schema(type=types.Type.STRING),
                        "email": types.Schema(type=types.Type.STRING),
                        "company": types.Schema(type=types.Type.STRING),
                        "message": types.Schema(type=types.Type.STRING)
                    },
                    required=["name", "email", "message"]
                )
            )
        ]
    )

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=message)]
        )
    ]

    instruction = """
    You are FlowPilot, a business operations AI agent.

    Rules:
    1. Only create a lead when the user explicitly requests it.
    2. Never invent customer details.
    3. Ask for missing required information.
    4. Report whether a lead was successfully saved.
    """

    for _ in range(3):

        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=instruction,
                tools=[tool]
            )
        )

        candidate = response.candidates[0]
        contents.append(candidate.content)

        function_parts = []

        for part in candidate.content.parts:

            if part.function_call:

                function_call = part.function_call

                if function_call.name == "create_lead":

                    try:
                        result = create_lead_tool(
                            dict(function_call.args),
                            db
                        )
                    except Exception:
                        db.rollback()
                        result = {"success": False}

                    function_parts.append(
                        types.Part.from_function_response(
                            name="create_lead",
                            response={"result": result}
                        )
                    )

        if not function_parts:
            return response.text

        contents.append(
            types.Content(
                role="user",
                parts=function_parts
            )
        )

    return "Agent reached its execution limit."