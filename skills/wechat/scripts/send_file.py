#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送文件/图片脚本
功能：通过 PowerShell Set-Clipboard 复制文件到剪贴板并粘贴到微信聊天窗口
前提：聊天窗口已打开，光标已聚焦到输入框
"""

import pyautogui
import time
import sys
import os
import subprocess

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True


def copy_file_to_clipboard(file_path):
    """
    使用 PowerShell Set-Clipboard 复制文件到剪贴板
    
    Args:
        file_path: 文件绝对路径
    
    Returns:
        bool: 是否成功
    """
    abs_path = os.path.abspath(file_path)
    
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


def send_file(file_path, message=None):
    """
    发送文件/图片
    
    Args:
        file_path: 文件路径
        message: 附加消息（可选）
    """
    if not os.path.exists(file_path):
        print(f"[ERROR] 文件不存在：{file_path}")
        return False
    
    print(f"\n[步骤 1] 复制文件到剪贴板...")
    print(f"      文件：{file_path}")
    
    success = copy_file_to_clipboard(file_path)
    if not success:
        print("[ERROR] 复制文件到剪贴板失败")
        return False
    
    time.sleep(0.5)
    
    print("\n[步骤 2] 粘贴文件到微信...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.5)
    
    if message:
        print("\n[步骤 3] 发送文件...")
        pyautogui.press('enter')
        time.sleep(0.5)
        
        print("\n[步骤 4] 发送附加消息...")
        import pyperclip
        pyperclip.copy(message)
        time.sleep(0.3)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.5)
        pyautogui.press('enter')
    else:
        print("\n[步骤 3] 发送文件...")
        pyautogui.press('enter')
    
    time.sleep(1)
    
    print("\n[完成] 文件已发送")
    return True


def main(file_path, message=None):
    """主函数"""
    print("="*60)
    print("微信发送文件/图片")
    print("="*60)
    print(f"文件：{file_path}")
    if message:
        print(f"消息：{message}")
    print("="*60)
    
    success = send_file(file_path, message)
    
    print("\n" + "="*60)
    if success:
        print("[完成] 文件发送成功")
        return 0
    else:
        print("[失败] 文件发送失败")
        return 1


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python send_file.py <文件路径> [附加消息]")
        print("示例：python send_file.py test-image.png")
        print("      python send_file.py test.pdf '请查收文件'")
        sys.exit(1)
    
    file_path = sys.argv[1]
    message = ' '.join(sys.argv[2:]) if len(sys.argv) > 2 else None
    sys.exit(main(file_path, message))
