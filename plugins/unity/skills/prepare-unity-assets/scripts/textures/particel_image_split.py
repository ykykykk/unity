import os
from PIL import Image

def process_image(file_path):
    img = Image.open(file_path).convert('RGBA')
    r, g, b, a = img.split()

    # 合成 color 图像：R->RGB，A->A
    color_img = Image.merge('RGBA', (r, r, r, a))
    color_path = file_path.replace('_BC_E_M.png', '_color.png')
    color_img.save(color_path)
    print(f'生成 color: {color_path}')

    # 合成 emission 图像：B->RGB，无alpha
    emission_img = Image.merge('RGB', (b, b, b))
    emission_path = file_path.replace('_BC_E_M.png', '_emission.png')
    emission_img.save(emission_path)
    print(f'生成 emission: {emission_path}')

def batch_process_images(folder):
    for filename in os.listdir(folder):
        if filename.lower().endswith('_bc_e_m.png'):
            process_image(os.path.join(folder, filename))

if __name__ == '__main__':
    folder_path = input('请输入图片文件夹路径：').strip().strip('"').strip("'")
    if not os.path.isdir(folder_path):
        print('输入的文件夹路径无效，请检查！')
    else:
        batch_process_images(folder_path)
