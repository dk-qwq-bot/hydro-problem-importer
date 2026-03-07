import yaml

CONFIG_NAME = "problem.yaml"
MD_NAME = "problem_zh.md"

def get_problem_info(file_path: str):
    try:
        with open(file_path + CONFIG_NAME, 'r', encoding = 'utf-8') as f:
            data = yaml.safe_load(f)

            pid = data.get('pid', '')
            title = data.get('title', '')

            tags_list = data.get('tag') or []
            tag_str = ", ".join(tags_list)

        with open(file_path + MD_NAME, 'r', encoding = 'utf-8') as f:
            content = f.read()

        return {
            "pid": pid,
            "title": title,
            "tag": tag_str,
            "content": content,
        }

    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
        return None