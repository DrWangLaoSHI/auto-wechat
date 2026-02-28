#!/usr/bin/env python3
"""
微信搜索聊天脚本 - 快捷键版
功能：使�?Ctrl+F 快捷键搜索并打开指定聊天窗口
技巧：先打开文件传输助手激活焦点，再搜索目标聊�?"""

import pyautogui
import pyperclip
import time
import sys
import subprocess
import os

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True


def wake_wechat():
    """唤醒微信（调�?wechat-wake 技能）"""
    print("\n[前置] 唤醒微信...")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wake_script = os.path.join(script_dir, '..', '..', 'wechat-wake', 'scripts', 'wake_wechat.py')
    
    if os.path.exists(wake_script):
        subprocess.run([sys.executable, wake_script], check=True)
    else:
        print("      [WARN] 未找�?wechat-wake 脚本，跳过唤�?)
    time.sleep(1)


def open_search_box():
    """�?Ctrl+F 打开搜索�?""
    print("      �?Ctrl+F 打开搜索�?..")
    pyautogui.hotkey('ctrl', 'f')
    time.sleep(0.5)


def paste_and_enter(chat_name):
    """使用剪贴板粘贴文字并�?Enter"""
    print(f"      复制到剪贴板：{chat_name}")
    pyperclip.copy(chat_name)
    time.sleep(0.3)
    
    print("      �?Ctrl+V 粘贴...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.8)
    
    print("      �?Enter 选择第一个搜索结�?..")
    pyautogui.press('enter')
    time.sleep(1)


def search_chat(chat_name):
    """
    搜索聊天窗口（直接搜索目标）
    
    Args:
        chat_name: 聊天名称
    """
    # 步骤 1: 打开搜索�?    print("\n[步骤 1] 打开搜索�?..")
    open_search_box()
    
    # 步骤 2: 搜索目标聊天
    print(f"\n[步骤 2] 搜索：{chat_name}...")
    paste_and_enter(chat_name)
    
    # 步骤 3: 两次 ctrl+alt+w 重置焦点
    print("\n[步骤 3] 重置微信窗口焦点（Ctrl+Alt+X × 2�?..")
    print("      第一次：隐藏微信...")
    pyautogui.hotkey('ctrl', 'alt', 'x')
    time.sleep(1)
    
    print("      第二次：唤醒微信...")
    pyautogui.hotkey('ctrl', 'alt', 'x')
    time.sleep(1.5)
    
    # 完成
    print("\n[完成] 已进入聊天窗口，光标应已聚焦到输入框")
    time.sleep(0.5)


def main(chat_name):
    """主函�?""
    print("="*60)
    print("微信搜索聊天窗口 - 快捷键版")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print("="*60)
    
    # 步骤 0: 先唤醒微�?    wake_wechat()
    
    # 执行搜索
    search_chat(chat_name)
    
    # 结果
    print("\n" + "="*60)
    print("[完成] 聊天窗口已打开，光标应已聚焦到输入�?)
    print("="*60)
    return 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python search_chat.py <聊天名称>")
        print("示例：python search_chat.py '张三'")
        print("      python search_chat.py '项目�?")
        sys.exit(1)
    
    chat_name = ' '.join(sys.argv[1:])  # 支持带空格的名称
    sys.exit(main(chat_name))
