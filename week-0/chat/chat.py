import subprocess


def ask_claude(prompt):
    result = subprocess.run(
        ["claude", "-p", prompt],
        capture_output=True,
        encoding="utf-8"
    )
    return result.stdout


prompt = input("Prompt: ")

response = ask_claude(prompt)

print(response)