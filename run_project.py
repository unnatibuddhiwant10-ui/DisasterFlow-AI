"""
DisasterFlow AI - Unified Project Runner
Starts both the FastAPI backend and Vite React frontend concurrently.
"""

import os
import sys
import time
import urllib.request
import subprocess
import signal

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

BACKEND_PORT = 8010
FRONTEND_PORT = 5173


def print_banner():
    banner = r"""
  ____  _               _             _____ _                 _    ___ 
 |  _ \(_)___  __ _ ___| |_ ___ _ __ |  ___| | _____      __  / \  |_ _|
 | | | | / __|/ _` / __| __/ _ \ '__|| |_  | |/ _ \ \ /\ / / / _ \  | | 
 | |_| | \__ \ (_| \__ \ ||  __/ |   |  _| | | (_) \ V  V / / ___ \ | | 
 |____/|_|___/\__,_|___/\__\___|_|   |_|   |_|\___/ \_/\_/ /_/   \_\___|
                                                                        
    Spatiotemporal AI Predictive Risk & Emergency Decision Support
    ==============================================================
    """
    print(banner)


def check_port(host, port, timeout=2):
    import socket
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        s.close()
        return True
    except Exception:
        return False


def wait_for_backend(url="http://127.0.0.1:8010/health", timeout=15):
    print(f"[*] Waiting for backend to start at {url}...")
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                if resp.status == 200:
                    print(f"[+] Backend is ready and healthy!")
                    return True
        except Exception:
            time.sleep(0.5)
    return False


def main():
    print_banner()

    python_executable = sys.executable

    print(f"[*] Python path: {python_executable}")
    print(f"[*] Base directory: {BASE_DIR}")
    print(f"[*] Starting DisasterFlow AI backend on port {BACKEND_PORT}...")

    backend_proc = subprocess.Popen(
        [python_executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", str(BACKEND_PORT)],
        cwd=BACKEND_DIR
    )

    if not wait_for_backend(f"http://127.0.0.1:{BACKEND_PORT}/health", timeout=20):
        print("[-] Error: Backend failed to initialize within 20 seconds.")
        backend_proc.terminate()
        sys.exit(1)

    print(f"\n[*] Starting DisasterFlow AI frontend on port {FRONTEND_PORT}...")

    # On Windows, npm is npm.cmd
    npm_cmd = "npm.cmd" if os.name == "nt" else "npm"
    frontend_proc = subprocess.Popen(
        [npm_cmd, "run", "dev", "--", "--host", "127.0.0.1", "--port", str(FRONTEND_PORT)],
        cwd=FRONTEND_DIR
    )

    print("\n" + "=" * 65)
    print("   DISASTERFLOW AI IS RUNNING!")
    print(f"   > Web Dashboard : http://127.0.0.1:{FRONTEND_PORT}/")
    print(f"   > Backend API   : http://127.0.0.1:{BACKEND_PORT}/")
    print(f"   > API Docs      : http://127.0.0.1:{BACKEND_PORT}/docs")
    print("=" * 65)
    print("   Press Ctrl+C to stop both servers.\n")

    def signal_handler(sig, frame):
        print("\n[*] Shutting down DisasterFlow AI servers...")
        try:
            frontend_proc.terminate()
        except Exception:
            pass
        try:
            backend_proc.terminate()
        except Exception:
            pass
        print("[+] Servers stopped successfully.")
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    try:
        while True:
            time.sleep(1)
            if backend_proc.poll() is not None:
                print("[-] Backend process exited unexpectedly.")
                frontend_proc.terminate()
                break
            if frontend_proc.poll() is not None:
                print("[-] Frontend process exited unexpectedly.")
                backend_proc.terminate()
                break
    except KeyboardInterrupt:
        signal_handler(None, None)


if __name__ == "__main__":
    main()

