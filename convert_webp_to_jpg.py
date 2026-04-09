import os
from PIL import Image
import sys


def convert_webp_to_jpg(input_folder, output_folder=None, quality=90):
    """
    将文件夹中的所有webp图片转换为jpg格式

    参数:
    input_folder: 包含webp图片的文件夹路径
    output_folder: 输出jpg图片的文件夹路径（如果为None，则在原文件夹创建"jpg_output"子文件夹）
    quality: jpg图片质量，1-100，默认90
    """
    # 设置输出文件夹
    if output_folder is None:
        output_folder = os.path.join(input_folder, "jpg_output")

    # 创建输出文件夹
    os.makedirs(output_folder, exist_ok=True)

    # 支持的webp扩展名
    webp_extensions = {'.webp'}

    # 统计变量
    converted_count = 0
    failed_count = 0

    print(f"开始转换: {input_folder}")
    print(f"输出到: {output_folder}")
    print("-" * 50)

    # 遍历文件夹中的所有文件
    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)

        # 检查是否是文件
        if not os.path.isfile(file_path):
            continue

        # 获取文件扩展名
        _, ext = os.path.splitext(filename)
        ext_lower = ext.lower()

        # 检查是否是webp文件
        if ext_lower not in webp_extensions:
            continue

        try:
            # 生成输出文件名（将.webp替换为.jpg）
            output_filename = filename[:-5] + ".jpg"
            output_path = os.path.join(output_folder, output_filename)

            # 打开并转换图片
            with Image.open(file_path) as img:
                # 转换为RGB模式（处理可能的RGBA/透明度）
                if img.mode in ('RGBA', 'LA', 'P'):
                    # 创建一个白色背景
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    # 将图片粘贴到白色背景上
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background
                elif img.mode != 'RGB':
                    img = img.convert('RGB')

                # 保存为jpg
                img.save(output_path, 'JPEG', quality=quality, optimize=True)

            print(f"✓ 转换成功: {filename} -> {output_filename}")
            converted_count += 1

        except Exception as e:
            print(f"✗ 转换失败: {filename} - 错误: {str(e)}")
            failed_count += 1

    print("-" * 50)
    print(f"转换完成!")
    print(f"成功: {converted_count} 个文件")
    print(f"失败: {failed_count} 个文件")

    if converted_count > 0:
        print(f"所有转换后的图片已保存到: {output_folder}")


def main():
    """主函数，处理命令行参数"""
    # 检查PIL是否已安装
    try:
        from PIL import Image
    except ImportError:
        print("错误: 需要安装Pillow库")
        print("请运行: pip install Pillow")
        return

    # 获取用户输入的文件夹路径
    if len(sys.argv) > 1:
        input_folder = sys.argv[1]
    else:
        # 如果没有命令行参数，提示用户输入
        input_folder = input("请输入包含webp图片的文件夹路径: ").strip()

    # 检查文件夹是否存在
    if not os.path.exists(input_folder) or not os.path.isdir(input_folder):
        print(f"错误: 文件夹 '{input_folder}' 不存在或不是有效的文件夹")
        return

    # 询问输出文件夹
    use_default = input("是否使用默认输出文件夹? (y/n, 默认:y): ").strip().lower()
    if use_default in ('n', 'no'):
        output_folder = input("请输入输出文件夹路径: ").strip()
    else:
        output_folder = None

    # 询问图片质量
    quality_input = input("请输入jpg图片质量 (1-100, 默认:100): ").strip()
    try:
        quality = int(quality_input) if quality_input else 100
        quality = max(1, min(100, quality))  # 确保在1-100范围内
    except ValueError:
        print(f"使用默认质量: 100")
        quality = 100

    # 执行转换
    convert_webp_to_jpg(input_folder, output_folder, quality)


if __name__ == "__main__":
    main()