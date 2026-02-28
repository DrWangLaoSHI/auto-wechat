#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信发送消息脚本（完整版）
功能：唤醒微信 → 搜索聊天 → 发送文本消息
用法：
    python send_message.py 文件传输助手 测试消息
    python send_message.py 张三 你好，最近怎么样？
    python send_message.py 文件传输助手 测试消息 --no-signature
"""

import pyautogui
import pyperclip
import time
import sys
import os
import subprocess

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WECHAT_WAKE = os.path.join(SCRIPT_DIR, 'wake.py')
WECHAT_SEARCH = os.path.join(SCRIPT_DIR, 'search_chat.py')


def send_message(message, add_signature=True):
    """
    在已打开的聊天窗口中发送消息
    
    Args:
        message: 消息内容
        add_signature: 是否添加签名后缀
    """
    signature = "\n\n" + "-"*34 + "\n[小虎] 本消息由王老师 AI 助理自动发送"
    if add_signature:
        message = message + signature
    
    print("\n[步骤 3] 复制消息到剪贴板...")
    print("      消息内容：" + message[:50] + "...")
    pyperclip.copy(message)
    time.sleep(0.3)
    
    print("\n[步骤 4] 粘贴到输入框...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)
    
    print("\n[步骤 5] 按 Enter 发送...")
    pyautogui.press('enter')
    time.sleep(1)
    
    print("\n[完成] 消息已发送")


def main(chat_name, message, add_signature=True):
    """主函数 - 完整流程"""
    print("="*60)
    print("微信自动化 - 发送文本消息")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print(f"消息内容：{message[:50]}...")
    print("="*60)
    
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
    
    # 步骤 3-5: 发送消息
    send_message(message, add_signature)
    
    print("\n" + "="*60)
    print("[OK] 消息已发送到：" + chat_name)
    print("="*60)
    return True


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法：python send_message.py <聊天名称> <消息内容> [--no-signature]")
        print("示例：")
        print("  python send_message.py 文件传输助手 测试消息")
        print("  python send_message.py 张三 你好，最近怎么样？")
        print("  python send_message.py 文件传输助手 测试 --no-signature")
        sys.exit(1)
    
    chat_name = sys.argv[1]
    args = sys.argv[2:]
    add_signature = '--no-signature' not in args
    if '--no-signature' in args:
        args.remove('--no-signature')
    message = ' '.join(args)
    
    success = main(chat_name, message, add_signature)
    sys.exit(0 if success else 1)
