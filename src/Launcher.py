import subprocess
import time

#start weather fetch
fetcher = subprocess.Popen(
    ["python", "WeatherAPI.py"],
    cwd="./Backend"
)

time.sleep(2)

backend = subprocess.Popen(
    ["python", "-m", "uvicorn", "main:app", "--reload"],
    cwd="./Backend"
)

frontend = subprocess.Popen(
    [r"C:\Program Files\nodejs\npm.cmd","run","dev"],
    cwd="../"
)

try:
    fetcher.wait()
    backend.wait()
    frontend.wait()

except KeyboardInterrupt:
    print("Stopping everything...")
    fetcher.terminate()
    backend.terminate()
    frontend.terminate()