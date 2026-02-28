#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送文件/图片脚本（完整版）
功能：唤醒微信 → 搜索聊天 → 发送文件/图片
用法：
    python send_file.py 文件传输助手 C:/path/to/image.png
    python send_file.py 张三 C:/path/to/file.pdf
"""

import pyautogui
import time
import sys
import os
import subprocess

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WECHAT_WAKE = os.path.join(SCRIPT_DIR, 'wake.py')
WECHAT_SEARCH = os.path.join(SCRIPT_DIR, 'search_chat.py')


def copy_file_to_clipboard(file_path):
    """
    使用 PowerShell Set-Clipboard 复制文件到剪贴板
    
    Args:
        file_path: 文件绝对路径
    
    Returns:
        bool: 是否成功
    """
    abs_path = os.path.abspath(file_path)
    
    print(f"\n[步骤 3] 复制文件到剪贴板...")
    print(f"      文件：{file_path}")
    print(f"      执行 PowerShell 命令...")
    ps_command = f"Set-Clipboard -Path '{abs_path}'"
    
    result = subprocess.run(
        ['powershell', '-Command', ps_command],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("      [OK] 文件已复制到剪贴板")
        return True
    else:
        print("[ERROR] PowerShell 命令失败：" + result.stderr)
        return False


def send_file(file_path):
    """
    发送文件/图片（假设聊天窗口已打开）
    
    Args:
        file_path: 文件路径
    """
    if not os.path.exists(file_path):
        print(f"[ERROR] 文件不存在：{file_path}")
        return False
    
    # 步骤 3: 复制文件到剪贴板
    success = copy_file_to_clipboard(file_path)
    if not success:
        print("[ERROR] 复制文件失败")
        return False
    
    time.sleep(0.5)
    
    print("\n[步骤 4] 粘贴文件到微信...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.5)
    
    print("\n[步骤 5] 发送文件...")
    pyautogui.press('enter')
    time.sleep(1)
    
    print("\n[完成] 文件已发送")
    return True


def main(chat_name, file_path):
    """主函数 - 完整流程"""
    print("="*60)
    print("微信自动化 - 发送文件/图片")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print(f"文件路径：{file_path}")
    print("="*60)
    
    if not os.path.exists(file_path):
        print(f"[ERROR] 文件不存在：{file_path}")
        return False
    
    # 步骤 1: 唤醒微信
    print("\n[步骤 1/5] 唤醒微信...")
    if os.path.exists(WECHAT_WAKE):
        result = subprocess.run([sys.executable, WECHAT_WAKE], capture_output=True, text=True)
        if result.returncode != 0:
            print("[WARN] 唤醒微信失败，继续尝试...")
    else:
        print("[WARN] wake.py 不存在，跳过")
    time.sleep(1)
    
    # 步骤 2: 搜索聊天
    print(f"\n[步骤 2/5] 搜索'{chat_name}'...")
    if os.path.exists(WECHAT_SEARCH):
        result = subprocess.run([sys.executable, WECHAT_SEARCH, chat_name], 
                              capture_output=True, text=True)
        if result.returncode != 0:
            print("[ERROR] 搜索聊天窗口失败")
            print(result.stderr)
            return False
    else:
        print("[WARN] search_chat.py 不存在，跳过")
    time.sleep(2)
    
    # 步骤 3-5: 发送文件
    success = send_file(file_path)
    
    print("\n" + "="*60)
    if success:
        print("[OK] 文件已发送到：" + chat_name)
        return True
    else:
        print("[失败] 文件发送失败")
        return False


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法：python send_file.py <聊天名称> <文件路径>")
        print("示例：")
        print("  python send_file.py 文件传输助手 C:\\image.png")
        print("  python send_file.py 张三 C:\\document.pdf")
        sys.exit(1)
    
    chat_name = sys.argv[1]
    file_path = sys.argv[2]
    
    success = main(chat_name, file_path)
    sys.exit(0 if success else 1)
