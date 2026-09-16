# -*- coding: utf-8 -*-
"""
生成 PNG (最大压缩版本)
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageOps


def select_image_file():
    root = tk.Tk()
    root.withdraw()

    filetypes = [
        ("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tga;*.tif;*.tiff"),
        ("All files", "*.*"),
    ]

    filepath = filedialog.askopenfilename(
        title="选择要处理的图片",
        filetypes=filetypes
    )

    root.update()
    root.destroy()
    return filepath if filepath else None


def process_image(filepath):
    img = Image.open(filepath).convert("RGBA")
    r, g, b, a = img.split()

    new_r = b
    new_a = ImageOps.invert(g)
    new_g = g
    new_b = b

    new_img = Image.merge("RGBA", (new_r, new_g, new_b, new_a))

    base, _ = os.path.splitext(filepath)
    out_path = base + "_orm.png"

    # ---- PNG最大压缩 ----
    new_img.save(
        out_path,
        format="PNG",
        optimize=True,
        compress_level=9
    )

    return out_path


def main():
    filepath = select_image_file()
    if not filepath:
        print("未选择图片")
        return

    try:
        out_path = process_image(filepath)
    except Exception as e:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("错误", f"处理失败：\n{e}")
        root.update()
        root.destroy()
        return

    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("完成", f"已生成：\n{out_path}")
    root.update()
    root.destroy()

    print(f"处理完成：{out_path}")


if __name__ == "__main__":
    main()
