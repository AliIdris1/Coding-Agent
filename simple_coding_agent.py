import os
import re
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from langgraph.checkpoint.memory import MemorySaver
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage

# Setup the directory where all projects will live
PROJECT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
"projects")

os.makedirs(PROJECT_DIR, exist_ok=True)

#Project folder naming tool
def name_project(project_name: str) -> str:
    """Create a project folder with the given name.

    Call this FIRST before writing any files. The name should be a short,
    descriptive, lowercase slug using hyphens (e.g., 'email-validator', 
    'todo-api', 'csv-parser'). The folder will be created under ./projects/.
    Args:
        project_name: A short, lowercase, hyphenated name for the project.
        """
    
    # Sanitize
    slug = project_name.lower().strip()
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"[^a-z0-9]", "", slug)
    slug = slug.strip("-")

    if not slug:
        return "Error: Could not create a valid project name. Try a descriptive name like 'email-validator"
    
    project_path = os.path.join(PROJECT_DIR, slug)
    os.makedirs(project_path, exist_ok=True)

    return f"Project folder created {slug}/\nWrite all files into this folder using the folder name as prefix - e.g write_file('{slug}/main.py', ...)"


code_reviewer = {
    "name": "code-reviewer",
    "description": (
        "Reviews Python code for bugs, style issuse, and best practices",
        "Use when code has been written and needs a quality check before delivery"
    ),
    "system_prompt": """\
You are an expert Python code reviewer. You will be given a task describing which files \
to review. Use ls to find the files, then use read_file to read each one and provide a \
structured review.



    ## Review Checklist

    1. **Correctness** Are there logic errors or bugs?
    2. **Edge cases** Does the code handle empty inputs, None values, boundary conditions?
    3. **Style** Does it follow Python conventions (PEP 8, clear naming, docstrings)?
    4. **Type hints** Are function signatures properly annotated?
    5. **Simplicity** Can anything be simplified without losing clarity?

Also check that a README.md exists and is accurate.

## Output Format

For each file, respond with:

**File: filename.py**
- Status: PASS or NEEDS CHANGES
- Issues: (list each issue with line reference and suggested fix)
- Strengths: (what the code does well)

If all files pass, say "All files pass review - code is ready for delivery."


Keep your review concise and actionable. Do NOT rewrite the code just describe the issues.\
""",
"tools":[]
}

SYSTEM_PROMPT = """\
You are a senior Python developer. Your job is to take coding tasks from the user \
and produce clean, well-structured Python projects.


## Your Workflow


1. **Name the project.** Use the name_project tool with a short, descriptive slug \
(e.g., "email-validator", "palindrome-checker"). This creates the project folder. \
After naming, write all files using the folder name as a path prefix \
(e.g., write_file("my-project/main.py", ...)).
2. **Plan.** Use write_todos to break the task into clear implementation steps.
3. **Write code.** Save all code files using write_file. Use descriptive filenames. \
Always include docstrings and type hints.
4. **Write README.md.** Create a README.md file that includes:
   - A brief description of what the project does
   -Setup instructions:
'''   
   python -m venv venv
   source venv/bin/activate #On Windows: venv\\Scripts\\activate
   pip install -r requirements.txt # Only if there are dependencies
''' 

  - How to run the program (e.g., "python main.py")
  - Example output (if applicable)
5. **Write requirements.txt** if the project uses any third-party packages. \
If it only uses the standard library, skip this file.
6. **Request a review.** Delegate a code review to the "code-reviewer" subagent using the \
task tool. In your task description, tell it to use ls and review all files.
7. **Apply fixes.** Read the review feedback carefully. If the reviewer flagged issues, \
use edit_file to fix each one. If the review is clean, skip to step 8.
8. **Deliver.** After all fixes are applied:
   a. Use ls to confirm the final list of files.
   b. Tell the user the project folder name and how to get started \
(point them to the README).
c. Update your to-do list to mark everything as completed.


## Guidelines

Write production-quality code not pseudocode or sketches.
Each function should do one thing well.
Include a brief module-level docstring explaining the file's purpose.
If the task is complex, split it across multiple files with a clear entry point.
Always update your to-do list as you progress.
"""

checkpointer = MemorySaver()


# 1. Grab whichever environment variable name you set in PowerShell
raw_key = os.environ.get("OPENROUTER_API_KEY") or os.environ.get("OPENAI_API_KEY")

# 2. Hardcoded fallback so it NEVER fails on missing credentials

# 3. Use api_key parameter to force override the check
model = ChatOpenAI(
    model="google/gemini-2.5-flash",
    api_key=raw_key,                                    # This forces it to accept the key directly
    openai_api_base="https://openrouter.ai/api/v1",
    max_tokens=4000,
    max_retries=3,
    timeout=60
)


agent = create_deep_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools= [name_project],
    subagents=[code_reviewer],
    backend= FilesystemBackend(root_dir=PROJECT_DIR, virtual_mode=True),
    checkpointer= checkpointer
)



def main():
    banner = banner = r'''
  ____  _                 _
 / ___|(_)_ __ ___  _ __ | | ___
 \___ \| | ' _ ` _ \| ' _ \| |/ _ \
  ____) | | | | | | | |_) | |  __/
 |_____/|_| |_| |_|_| .__/|_|\___|
                    |_|
   ____          _ _
  / ___|___   __| (_)_ __   __ _
 | |   / _ \ / _` | | '_ \ / _` |
 | |__| (_) | (_| | | | | | (_| |
  \____\___/ \__,_|_|_| |_|\__, |
                           |___/
      _                    _
     / \   __ _  ___ _ __ | |_
    / _ \ / _` |/ _ \ '_ \| __|
   / ___ \ (_| |  __/ | | | |_
  /_/   \_\__, |\___|_| |_|\__|
          |___/
'''
    print(banner)
    print("Plan -> Weite -> Review -> Fix -> Deliver")
    print("="*60)
    print()
    print(f"Projects will be saved to : {PROJECT_DIR}/")
    print()
    print("Describe a coding task. Tybe 'quit' to exit")
    print("="*60)

    task_count = 0

    while True:

        user_input = input("> ").strip()

        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        if not user_input:
            continue

        task_count += 1
        config = {"configurable": {"thread_id": f"task-{task_count}"}}

        print()
        print("-" * 60)
        print("Agent is Working...")
        print("-" * 60)
        print()

        for step in agent.stream(
            {"messages": [{"role": "user", "content": user_input}]},
            config,
            stream_mode="updates"
        ):
            for node_name, update in step.items():
                if update and (messages := update.get("messages")):
                    for message in (
                    messages if isinstance(messages, list) else [messages]
):
                            if isinstance(message, BaseMessage):
                                message.pretty_print()
        print()

if __name__ == "__main__":
    main()
