import subprocess


def ask_claude(prompt, instructions):
    result = subprocess.run(
        ["claude", "-p", prompt, "--system-prompt", instructions],
        capture_output=True,
        encoding="utf-8"
    )
    return result.stdout


user_prompt = input("Prompt: ")
system_prompt = "Limit your answer to one sentence."

response = ask_claude(user_prompt, system_prompt)

print(response)