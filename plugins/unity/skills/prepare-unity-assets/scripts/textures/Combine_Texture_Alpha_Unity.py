import os
from PIL import Image

def create_rgba_from_diffuse_alpha(diffuse_path, alpha_path, output_path):
    """
    合成 RGBA PNG：
    - RGB = Diffuse（从 diffuse 图取）
    - A   = Alpha（优先 alpha_path 的灰度；若 diffuse 自带 alpha 则用 diffuse alpha；都没有则 A=255）
    """
    if os.path.exists(output_path):
        print(f"Skipped: RGBA already exists at {output_path}")
        return

    try:
        if not os.path.exists(diffuse_path):
            print(f"Error: Diffuse not found: {diffuse_path}")
            return

        diffuse_img = Image.open(diffuse_path)

        # 统一尺寸基准
        width, height = diffuse_img.size

        # 准备 RGB
        diffuse_rgb = diffuse_img.convert("RGB")

        # 准备 A
        alpha_img = None

        # 1) 优先使用单独的 alpha 贴图
        if alpha_path and os.path.exists(alpha_path):
            a = Image.open(alpha_path).convert("L")
            if a.size != (width, height):
                print(f"Error: Size mismatch. Diffuse={diffuse_img.size}, Alpha={a.size}")
                return
            alpha_img = a
        else:
            # 2) 否则如果 diffuse 自带 alpha，就取出来
            if diffuse_img.mode in ("RGBA", "LA") or ("transparency" in diffuse_img.info):
                diffuse_rgba = diffuse_img.convert("RGBA")
                alpha_img = diffuse_rgba.getchannel("A")
            else:
                # 3) 都没有则全不透明
                alpha_img = Image.new("L", (width, height), color=255)

        # 合成
        rgba = Image.merge("RGBA", (*diffuse_rgb.split(), alpha_img))
        rgba.save(output_path, "PNG")
        print(f"Created RGBA: {output_path}")

    except Exception as e:
        print(f"Error: {e} while processing diffuse={diffuse_path}")


def _is_image_file(name: str) -> bool:
    ext = os.path.splitext(name.lower())[1]
    return ext in [".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".bmp", ".webp"]


def process_textures(input_folder):
    """
    识别 diffuse/basecolor/albedo 与 alpha/opacity/mask/cutout，自动生成 RGBA PNG
    """
    all_files = [
        f for f in os.listdir(input_folder)
        if not f.endswith(".meta") and _is_image_file(f)
    ]

    # 关键词你也可以按自己命名习惯增删
    diffuse_keys = ["diffuse", "albedo", "basecolor", "base_color", "color", "col", "bc"]
    alpha_keys = ["alpha", "opacity", "transparent", "transparency", "mask", "cutout", "opac"]

    diffuse_files = [f for f in all_files if any(k in f.lower() for k in diffuse_keys)]
    alpha_files = [f for f in all_files if any(k in f.lower() for k in alpha_keys)]

    print("Diffuse candidates:", diffuse_files)
    print("Alpha candidates:", alpha_files)

    # 对每个 diffuse 找可能的 alpha
    for d in diffuse_files:
        d_path = os.path.join(input_folder, d)

        # 简单“前缀”匹配：下划线前；若无下划线就用不带后缀的主名
        name_no_ext = os.path.splitext(d)[0]
        prefix = name_no_ext.split("_")[0]

        matched_alpha = next((a for a in alpha_files if prefix in os.path.splitext(a)[0]), None)
        a_path = os.path.join(input_folder, matched_alpha) if matched_alpha else None

        # 输出名：把 diffuse/basecolor/albedo 等替换成 DiffuseRGBA；否则末尾加 _rgba
        lower = d.lower()
        out_name = None
        for k in ["diffuse", "albedo", "basecolor", "base_color"]:
            if k in lower:
                out_name = lower.replace(k, "DiffuseRGBA")
                break
        if not out_name:
            base, _ = os.path.splitext(d)
            out_name = f"{base}_rgba.png"
        else:
            # 统一输出 png
            out_name = os.path.splitext(out_name)[0] + ".png"

        out_path = os.path.join(input_folder, out_name)

        create_rgba_from_diffuse_alpha(d_path, a_path, out_path)


if __name__ == "__main__":
    folder = input("输入纹理所在文件夹路径: ").strip().strip('"')
    if os.path.isdir(folder):
        process_textures(folder)
    else:
        print("路径无效，请重新输入。")
