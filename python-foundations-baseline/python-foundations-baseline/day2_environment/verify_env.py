import sys
import subprocess

print("=== Environment Verification ===")
print(f"Python Version: {sys.version.split()[0]}")

for tool in ["git", "jupyter"]:
    try:
        output = subprocess.check_output([tool, "--version"], text=True).strip()
        print(f"{tool.capitalize()}: {output.splitlines()[0]}")
    except (FileNotFoundError, subprocess.CalledProcessError):
        print(f"{tool.capitalize()}: Not found in PATH")

print("Environment check complete!")
