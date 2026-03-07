# Hydro 题目批量导入工具

由于不同 Hydro 版本导入经常发生错误所以写了这个项目

一个使用 Python 编写的工具，用于通过模拟网页请求的方式，自动向 HydroOJ 批量导入题目。

该工具适用于 ACM / OI 题目管理场景，可将本地题目文件快速上传到 HydroOJ 服务器，减少人工导入的工作量。

---

## 功能特性

* 自动登录 HydroOJ
* 批量导入本地题目
* 使用 Python 模拟浏览器请求
* 支持自定义题目文件结构
* 适用于 HydroOJ 题目管理与数据迁移

---

## 环境要求

安装依赖：

```bash
pip install -r requirements.txt
```

---

## 项目结构示例

```
.
├── README.md
├── data       
│   └── 1726             # 题目文件夹
│       ├── problem.yaml   # 题目配置
│       ├── problem_zh.md  # 中文题面
│       └── testdata       # 测试数据
│           ├── 1.in
│           ├── 1.out
│           ├── 2.in
│           └── 2.out
├── .env                   # 配置文件
├── main.py                # 主程序入口 
├── parse.py               # 处理题目配置
├── upload.py              # 上传逻辑
└── requirements.txt
```

---

## 使用方法

### 1 配置账号信息

在`.env`中填写 HydroOJ 账号信息（可参照`.env.example`）：

```python
uname = "your_username"
password = "your_password"
url = "http://your-hydro-server"
```

### 2 运行导入脚本

```bash
python main.py
```

程序将自动执行：

1. 登录 HydroOJ
2. 读取本地题目文件
3. 上传题目
