"""
文件批量重命名工具
"""
import logging
import os

logging.basicConfig(
    level=logging.DEBUG, 
    format='%(asctime)s -%(name)s- %(levelname)s - %(message)s',)

logger = logging.getLogger(__name__)    


def list_files(directory):
    """列出目录中的所有文件(不包括子目录)"""
    logger.debug(f"列出目录: {directory} ")
    if not os.path.exists(directory):
        raise FileNotFoundError(f"目录不存在: {directory}") 
    if not os.path.isdir(directory):
        raise ValueError(f"路径不是目录: {directory}")
    files= [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    logger.info(f"找到{len(files)}个文件")
    return sorted(files)


def generate_new_name(prefix, index,extension):
    """生成新的文件名：前缀_序号.扩展名"""
    new_name = f"{prefix}_{index:03d}{extension}"
    logger.debug(f"生成新文件名: {new_name}")
    return new_name


def rename_files(directory, prefix):
    """批量重命名目录下的文件"""
    logger.info(f"开始重命名文件，目录: {directory}, 前缀: {prefix}")
    files = list_files(directory)
    renamed = []

    for index, filename in enumerate(files, start=1):
        extension = os.path.splitext(filename)[1]
        new_name = generate_new_name(prefix, index, extension)
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_name)
        try:
            os.rename(old_path, new_path)
            logger.info(f"重命名成功: {filename} -> {new_name}")
            renamed.append((filename, new_name))
        except PermissionError as e:
            logger.error(f"重命名失败(权限不足): {filename} -> {new_name}, 错误: {e}")


    logger.info(f"完成重命名，共重命名 {len(renamed)} 个文件")
    return renamed

def main():
    directory = input("请输入文件所在目录: ")
    prefix = input("请输入文件名前缀: ")
    try:
        results = rename_files(directory, prefix)
        print(f"\n完成！共重命名 {len(results)} 个文件")
    except (FileNotFoundError, ValueError) as e:
        logger.error(e)
        print(f"错误: {e}")
    except ValueError as e:
        logger.error(e)
        print(f"错误: {e}")



if __name__ == "__main__":
    main()
