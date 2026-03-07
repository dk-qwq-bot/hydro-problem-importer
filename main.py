import requests

from upload import upload_problem
from pathlib import Path

import os
from dotenv import load_dotenv

load_dotenv()

uname = os.getenv("uname")
password = os.getenv("password")
url = os.getenv("url")
problems_path = "./data/"

if __name__ == "__main__":
    session = requests.Session()

    data = {
        "uname": uname,
        "password": password,
    }
    r = session.post(f"{url}/login?redirect=%2Fp", data = data)

    print(f'login status_code: {r.status_code}')

    for file_path in Path(problems_path).iterdir():
        if file_path.is_dir():
            print(f"Processing problem in {file_path}...")
            ok = upload_problem(session, url, str(file_path) + "/")
            if ok:
                print("upload problem {file_path} success")
            else:
                print("upload problem {file_path} failed")
                break