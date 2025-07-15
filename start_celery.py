import subprocess
import sys

if __name__ == "__main__":
    subprocess.run([
        sys.executable, "-m", "celery", 
        "-A", "app.tasks.celery_app", 
        "worker", "--loglevel=info"
    ])