#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信搜索聊天脚本 - 快捷键版
功能：使用 Ctrl+F 快捷键搜索并打开指定聊天窗口
技巧：先打开文件传输助手激活焦点，再搜索目标聊天
"""

import pyautogui
import pyperclip
import time
import sys
import subprocess
import os

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True


def wake_wechat():
    """唤醒微信（调用 wechat-wake 技能）"""
    print("\n[前置] 唤醒微信...")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wake_script = os.path.join(script_dir, 'wake.py')
    
    if os.path.exists(wake_script):
        subprocess.run([sys.executable, wake_script], check=True)
    else:
        print("      [WARN] 未找到 wake.py 脚本，跳过唤醒")
    time.sleep(1)


def open_search_box():
    """按 Ctrl+F 打开搜索框"""
    print("      按 Ctrl+F 打开搜索框...")
    pyautogui.hotkey('ctrl', 'f')
    time.sleep(0.5)


def paste_and_enter(chat_name):
    """使用剪贴板粘贴文字并按 Enter"""
    print(f"      复制到剪贴板：{chat_name}")
    pyperclip.copy(chat_name)
    time.sleep(0.3)
    
    print("      按 Ctrl+V 粘贴...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.8)
    
    print("      按 Enter 选择第一个搜索结果...")
    pyautogui.press('enter')
    time.sleep(1)


def search_chat(chat_name):
    """
    搜索聊天窗口（直接搜索目标）
    
    Args:
        chat_name: 聊天名称
    """
    print("\n[步骤 1] 打开搜索框...")
    open_search_box()
    
    print(f"\n[步骤 2] 搜索：{chat_name}...")
    paste_and_enter(chat_name)
    
    print("\n[步骤 3] 重置微信窗口焦点（Ctrl+Alt+W × 2）...")
    print("      第一次：隐藏微信...")
    pyautogui.hotkey('ctrl', 'alt', 'w')
    time.sleep(1)
    
    print("      第二次：唤醒微信...")
    pyautogui.hotkey('ctrl', 'alt', 'w')
    time.sleep(1.5)
    
    print("\n[完成] 已进入聊天窗口，光标应已聚焦到输入框")
    time.sleep(0.5)


def main(chat_name):
    """主函数"""
    print("="*60)
    print("微信搜索聊天窗口 - 快捷键版")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print("="*60)
    
    wake_wechat()
    search_chat(chat_name)
    
    print("\n" + "="*60)
    print("[完成] 聊天窗口已打开，光标应已聚焦到输入框")
    print("="*60)
    return 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python search_chat.py <聊天名称>")
        print("示例：python search_chat.py '张三'")
        print("      python search_chat.py '项目群'")
        sys.exit(1)
    
    chat_name = ' '.join(sys.argv[1:])
    sys.exit(main(chat_name))
