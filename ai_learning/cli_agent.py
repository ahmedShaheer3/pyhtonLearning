from dotenv import load_dotenv
load_dotenv()

import os
import json
from google import genai
import subprocess
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


ALLOWED_COMMANDS = ["ls", "pwd", "mkdir", "touch", "cat", "echo", "python3", "uv", "pip"]
WRITE_COMMANDS = ["mkdir", "touch", "echo", "python3", "uv"]  # commands that change things


# this willl execute the  linux command in the terminal like cli
def run_sys_command(cmd:str):
    # subprocess — you CAN capture output
    # this will stripe the spaces and then split the cmd by spaces and then get the first element which is the command
    base_command = cmd.strip().split(" ")[0]
    if base_command not in ALLOWED_COMMANDS:
        return {
            "stdout": "Error: Command not allowed",
            "stderr": "Error: Command not allowed",
            "returncode": 1
        }

    if base_command in WRITE_COMMANDS:
        confirm = input(f"Are you sure you want to run {cmd}? (y/n): ")
        if confirm.lower() not in ["y", "yes"]:
            return {
                "stdout": "Error: Command not allowed",
                "stderr": "Error: Command not allowed",
                "returncode": 1
            }

    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            cwd="./workspace",  # child process starts here, can't easily escape
            timeout=10
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            "stdout": "Error: Command timed out",
            "stderr": "Error: Command timed out",
            "returncode": 1
        }
    except Exception as e:
        return {
            "stdout": "Error: Command failed",
            "stderr": str(e),
            "returncode": 1
        }


available_functions = {
    "run_sys_command": run_sys_command
}



cli_tool = {
    "type": "function",
    "name": "run_sys_command",
    "description": """Runs a system command inside the ./workspace directory.
    Only these commands are allowed: ls, pwd, mkdir, touch, cat, echo, python3, uv.
    All files must be created inside workspace/.
    Never use absolute paths or .. to navigate outside workspace.""",
    "parameters": {
        "type": "object",
        "properties": {
            "cmd": {
                "type": "string",
                "description": "The command to run. Must use only allowed commands."
            }
        },
        "required": ["cmd"]
    }
}

def main():
    print("--------------------------------")
    print("Welcome to the Cli !")
    print("You can use the following commands:")
    print("ls - list the files in the current directory")
    print("pwd - print the current working directory")
    print("mkdir - create a new directory")
    print("touch - create a new file")
    print("cat - read a file")
    print("echo - print a message")
    print("python3 - run a python script")
    print("uv - run a python package manager")
    print("exit - exit the program")
    print("help - show this help message")
    print("--------------------------------")
    while True:
        user_input = input("Enter a prompt: ")
        if(user_input.lower() == "exit"):
            print("--------------------------------")
            print("Exiting the program...")
            print("--------------------------------")
            break
        elif(user_input.lower() == "help"):
            print("--------------------------------")
            print("You can use the following commands:")
            print("ls - list the files in the current directory")
            print("pwd - print the current working directory")
            print("mkdir - create a new directory")
            print("touch - create a new file")
            print("cat - read a file")
            print("echo - print a message")
            print("python3 - run a python script")
            print("uv - run a python package manager")
            print("exit - exit the program")
            print("help - show this help message")
            print("--------------------------------")
            continue
        previous_id = None

        while True:
            interaction = client.interactions.create(
                model="gemini-2.5-flash",
                input=user_input,
                tools=[cli_tool],
                previous_interaction_id=previous_id,
                system_instruction="""You are a helpful coding assistant. 
                    You can run system commands to help with coding tasks.
                    NEVER run destructive commands like rm, rmdir, dd, mkfs, chmod 777, or anything that deletes or corrupts data.
                    NEVER read sensitive files like .env, .ssh, or anything containing keys or passwords.
                    Always prefer creating files in the workspace directory.
                    When in doubt, ask the user before running a command."""
            )
            print(f"Interaction Data is: {interaction}")

            function_results = []

            for step in interaction.steps:
                if step.type == "function_call":
                    fn = available_functions[step.name]
                    result = fn(**step.arguments)
                    print(f"Function {step.name} called with arguments {step.arguments} and returned {result}")
                    function_results.append({
                        "type": "function_result",
                        "name": step.name,
                        "call_id": step.id,
                        "result": [{"type": "text", "text": json.dumps(result)}]
                    })

            if not function_results:
                print(interaction.output_text)
                break

            user_input = function_results
            previous_id = interaction.id

if __name__ == "__main__":
    main()