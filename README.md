# File Renamer

文件批量重命名工具

## 功能

批量重命名指定目录下的文件，添加统一前缀和序号。

## 示例

```
重命名前：
photo1.jpg
photo2.jpg
photo3.jpg

重命名后：
vacation_001.jpg
vacation_002.jpg
vacation_003.jpg
```

## 安装

```powershell
# 激活虚拟环境
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

## 使用

```powershell
python src/renamer/main.py
```

## 测试

```powershell
pytest tests/ -v --cov=src/renamer
```
