import requests
import mimetypes

from parse import get_problem_info
from pathlib import Path

def upload_problem(session: requests.Session, url: str, problem_path: str) -> bool:

    info = get_problem_info(problem_path)

    if info:
        print("get problem: ")
        print(f"ID: {info['pid']} | 标题: {info['title']} | 标签: {info['tag']}")
    else:
        return False

    r = session.post(
        f"{url}/problem/create",
        data = info
    )

    if r.status_code == 200:
        pass
    else:
        print(f"FAIL create problem {info['pid']} {r.status_code}: {r.text}")
        return False

    for file_path in Path(problem_path + "testdata/").iterdir():
        if file_path.is_file():
            with open(file_path, 'rb') as f:
                content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
                files = {
                    "file": (file_path.name, f, content_type),
                }
                data = {
                    "filename": file_path.name,
                    "type": "testdata",
                    "operation": "upload_file",
                }
                r = session.post(
                    f"{url}/p/{info['pid']}/files",
                    data = data,
                    files = files,
                )

            if r.status_code == 200:
                # print(f"OK {file_path.name} 上传成功")
                pass
            else:
                print(f"FAIL upload {r.status_code}: {r.text}")
                return False
    return True