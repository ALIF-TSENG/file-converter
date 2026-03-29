from PIL import Image
import os


def create_ico_from_png(png_path, ico_path):
    """将PNG转换为ICO格式，包含多个尺寸"""
    img = Image.open(png_path)

    # 创建不同尺寸的图标
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]

    # 调整图像大小并保存为ICO
    img.save(ico_path, format="ICO", sizes=sizes)

    print(f"图标已转换: {ico_path}")


if __name__ == "__main__":
    png_path = "icon.png"
    ico_path = "icon.ico"

    if os.path.exists(png_path):
        create_ico_from_png(png_path, ico_path)
    else:
        print(f"找不到文件: {png_path}")
