# agents/coder.py
import os

from google.adk.agents import LlmAgent # type: ignore
import prompt
from tools.file_accses import (
    read_file,
    write_file,
    create_python_file,
    create_pdf_file,
    create_csv_file,
    create_json_file,
    create_html_file,
    
)
from tools.command_runner import(run_command)


coder_agent = LlmAgent(
    name="CoderAgent",
    model="gemini-2.5-flash-lite",
    description="An expert software engineer that writes, edits, and executes code.",
    instruction=[prompt.CODER_PROMPT,prompt.FILE_TOOL_PROMPT,prompt.SYSTEM_PROMPT,prompt.PLANNER_PROMPT,prompt.TESTER_PROMPT][0],
    tools=[
        
        read_file,
        write_file,
        create_python_file,
        create_pdf_file,
        create_csv_file,
        create_json_file,
        create_html_file,
        run_command,
    ],
)