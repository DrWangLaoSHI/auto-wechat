#!/usr/bin/env python3
"""
微信发送消息脚本
功能：在已打开的聊天窗口中发送文本消息
前提：聊天窗口已打开，光标已聚焦到输入框
"""

import pyautogui
import pyperclip
import time
import sys

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True


def send_message(message, add_signature=True):
    """
    发送消息
    
    Args:
        message: 消息内容
        add_signature: 是否添加签名后缀
    """
    # 添加签名后缀
    signature = "\n\n" + "-"*34 + "\n[小虎] 本消息由王老师 AI 助理自动发送"
    if add_signature:
        message = message + signature
    
    # 步骤 1: 复制消息到剪贴板
    print("\n[步骤 1] 复制消息到剪贴板...")
    print("      消息内容：" + message[:50] + "...")
    pyperclip.copy(message)
    time.sleep(0.3)
    
    # 步骤 2: 粘贴到输入框
    print("\n[步骤 2] 粘贴到输入框...")
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)
    
    # 步骤 3: 按 Enter 发送
    print("\n[步骤 3] 按 Enter 发送...")
    pyautogui.press('enter')
    time.sleep(1)
    
    # 完成
    print("\n[完成] 消息已发送")


def main(message, add_signature=True):
    """主函数"""
    print("="*60)
    print("微信发送消息")
    print("="*60)
    
    # 发送消息
    send_message(message, add_signature)
    
    # 结果
    print("\n" + "="*60)
    print("[完成] 消息发送成功")
    print("="*60)
    return 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python send_message.py <消息内容> [--no-signature]")
        print("示例：python send_message.py '测试消息'")
        print("      python send_message.py '测试消息' --no-signature")
        sys.exit(1)
    
    # 支持带空格的消息
    args = sys.argv[1:]
    add_signature = '--no-signature' not in args
    if '--no-signature' in args:
        args.remove('--no-signature')
    message = ' '.join(args)
    sys.exit(main(message, add_signature))
