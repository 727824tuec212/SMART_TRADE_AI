import subprocess
import webbrowser
import time
import os

print("=" * 60)
print("SMARTTRADE AI - AUTO LAUNCHER")
print("=" * 60)

print("\n1. Installing dependencies...")
subprocess.run(["python", "-m", "pip", "install", "-q", "fastapi", "uvicorn", "requests"], 
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("2. Starting backend server...")
server = subprocess.Popen(["python", "-m", "uvicorn", "api:app", "--reload"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("3. Waiting for server to start...")
time.sleep(3)

print("4. Opening web interface...")
html_path = os.path.abspath("index.html")
webbrowser.open(f"file:///{html_path}")

print("\n" + "=" * 60)
print("✅ SmartTrade AI is now running!")
print("=" * 60)
print("\nBackend: http://localhost:8000")
print("Frontend: Opened in your browser")
print("\nEnter a stock name and click Analyze!")
print("\nPress Ctrl+C to stop the server")
print("=" * 60)

try:
    server.wait()
except KeyboardInterrupt:
    print("\n\nStopping server...")
    server.terminate()
    print("Server stopped.")
