import os
from PIL import Image

def create_ms_map(main_path, metalness_path, output_path, main_type):
    """
    合成 RGBA: R=metalness or 0, G=0, B=0, A=smoothness
    main_type: 'roughness' 或 'smoothness'
    roughness 需要反转做 smoothness，smoothness 不反转
    """
    if os.path.exists(output_path):
        print(f"Skipped: MS map already exists at {output_path}")
        return

    try:
        if not os.path.exists(main_path):
            print(f"Error: Texture file not found at {main_path}")
            return
        main_img = Image.open(main_path).convert("L")
        width, height = main_img.size

        # 处理 smoothness 通道
        if main_type == "roughness":
            # 反转，得到 smoothness
            smoothness_img = Image.eval(main_img, lambda x: 255 - x)
        else:
            # 直接用 smoothness
            smoothness_img = main_img

        # 处理 metalness 通道
        if metalness_path and os.path.exists(metalness_path):
            metalness_img = Image.open(metalness_path).convert("L")
            if metalness_img.size != (width, height):
                print("Error: Metalness and Main texture size mismatch.")
                return
        else:
            metalness_img = Image.new("L", (width, height), color=0)

        ms_img = Image.new("RGBA", (width, height))

        for x in range(width):
            for y in range(height):
                m_val = metalness_img.getpixel((x, y))
                a_val = smoothness_img.getpixel((x, y))
                ms_img.putpixel((x, y), (m_val, 0, 0, a_val))

        ms_img.save(output_path, "PNG")
        print(f"Created MS map: {output_path}")

    except Exception as e:
        print(f"Error: {e} while processing {main_path}")

def process_textures(input_folder):
    """
    识别 roughness/smoothness/metalness 文件，自动生成 ms 贴图
    """
    all_files = [f for f in os.listdir(input_folder) if not f.endswith(".meta")]

    roughness_files = [f for f in all_files if "roughness" in f.lower()]
    smoothness_files = [f for f in all_files if "smoothness" in f.lower()]
    metalness_files = [f for f in all_files if any(k in f.lower() for k in ["metalness", "metallic", "metal"])]

    print("Roughness files:", roughness_files)
    print("Smoothness files:", smoothness_files)
    print("Metalness files:", metalness_files)

    # 处理 roughness 和 smoothness
    texture_list = [(f, "roughness") for f in roughness_files] + [(f, "smoothness") for f in smoothness_files]

    for tex_file, main_type in texture_list:
        tex_path = os.path.join(input_folder, tex_file)

        # 匹配前缀（下划线前/或文件名前半部分）
        prefix = tex_file.split("_")[0]
        matched_metalness = next((m for m in metalness_files if prefix in m), None)
        metalness_path = os.path.join(input_folder, matched_metalness) if matched_metalness else None

        if "roughness" in tex_file.lower():
            output_name = tex_file.lower().replace("roughness", "MetallicSmoothness")
        elif "smoothness" in tex_file.lower():
            output_name = tex_file.lower().replace("smoothness", "MetallicSmoothness")
        else:
            base_name, ext = os.path.splitext(tex_file)
            output_name = f"{base_name}_ms{ext}"

        output_path = os.path.join(input_folder, output_name)

        create_ms_map(tex_path, metalness_path, output_path, main_type)

if __name__ == "__main__":
    folder = input("输入纹理所在文件夹路径: ").strip()
    if os.path.isdir(folder):
        process_textures(folder)
    else:
        print("路径无效，请重新输入。")
