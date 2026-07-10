# main.py

import asyncio
import os

from google.adk.runners import Runner # type: ignore
from google.adk.sessions import InMemorySessionService # type: ignore
from google.genai import types # type: ignore

from agent_code import coder


APP_NAME = "coding_agent" 
USER_ID = "user1"
SESSION_ID = "session1"


async def main():
    # Create session service
    session_service = InMemorySessionService()

    # Create a session
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    # Create runner
    runner = Runner(
        app_name=APP_NAME,
        agent=coder.coder_agent,
        session_service=session_service,
    )

    print("=" * 60)
    print(" AI Coding Agent")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        prompt = input("\nYou: ")

        if prompt.lower() in ["exit", "quit"]:
            break

        message = types.Content(
            role="user",
            parts=[types.Part(text=prompt)],
        )

        print("\nAgent:")

        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=message,
        ):
            if event.is_final_response():
                print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())