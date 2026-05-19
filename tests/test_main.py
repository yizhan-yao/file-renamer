import os
import tempfile
import pytest
from renamer.main import list_files, generate_new_name, rename_files


def test_generate_new_name_basic():
    """测试基本的文件名生成"""
    result = generate_new_name("vacation", 1, ".jpg")
    assert result == "vacation_001.jpg"


def test_generate_new_name_large_index():
    """测试大序号"""
    result = generate_new_name("photo", 100, ".png")
    assert result == "photo_100.png"


def test_list_files():
    """测试列出文件"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建测试文件
        open(os.path.join(tmpdir, "a.txt"), "w").close()
        open(os.path.join(tmpdir, "b.txt"), "w").close()

        files = list_files(tmpdir)
        assert len(files) == 2
        assert "a.txt" in files
        assert "b.txt" in files


def test_rename_files():
    """测试批量重命名"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建测试文件
        open(os.path.join(tmpdir, "photo1.jpg"), "w").close()
        open(os.path.join(tmpdir, "photo2.jpg"), "w").close()

        results = rename_files(tmpdir, "vacation")
        assert len(results) == 2
        assert os.path.exists(os.path.join(tmpdir, "vacation_001.jpg"))
        assert os.path.exists(os.path.join(tmpdir, "vacation_002.jpg"))

def test_list_files_directory_not_found():
    """测试：目录不存在时抛出 FileNotFoundError"""
    import pytest
    with pytest.raises(FileNotFoundError):
        list_files("/不存在的目录/abc")


def test_list_files_not_a_directory():
    """测试：路径不是目录时抛出 ValueError"""
    import pytest
    import tempfile
    with tempfile.NamedTemporaryFile() as f:
        with pytest.raises(ValueError):
            list_files(f.name)
