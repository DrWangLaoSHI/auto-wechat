#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信自动化 - 通用入口脚本

功能：根据参数调用 send_message.py 或 send_file.py
用法：
    # 发送文本消息
    python main.py 文件传输助手 测试消息
    
    # 发送文件/图片
    python main.py 文件传输助手 C:/path/to/image.png --file
    
    # 不添加签名后缀
    python main.py 文件传输助手 测试消息 --no-signature
"""

import sys
import os
import subprocess

# 设置标准输出为 UTF-8 编码，解决 PowerShell 控制台中文乱码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WECHAT_SEND_MSG = os.path.join(SCRIPT_DIR, 'send_message.py')
WECHAT_SEND_FILE = os.path.join(SCRIPT_DIR, 'send_file.py')


def check_scripts():
    """检查所需脚本是否存在"""
    missing = []
    if not os.path.exists(WECHAT_SEND_MSG):
        missing.append('send_message.py')
    if not os.path.exists(WECHAT_SEND_FILE):
        missing.append('send_file.py')
    
    if missing:
        print("[ERROR] 缺少以下脚本：" + ", ".join(missing))
        return False
    return True


def send_text(chat_name, message, add_signature=True):
    """发送文本消息 - 调用 send_message.py"""
    cmd = [sys.executable, WECHAT_SEND_MSG, chat_name, message]
    if not add_signature:
        cmd.append('--no-signature')
    
    result = subprocess.run(cmd)
    return result.returncode == 0


def send_file(chat_name, file_path):
    """发送文件/图片 - 调用 send_file.py"""
    cmd = [sys.executable, WECHAT_SEND_FILE, chat_name, file_path]
    result = subprocess.run(cmd)
    return result.returncode == 0


def main():
    """主函数"""
    if len(sys.argv) < 3:
        print("微信自动化 - 通用入口脚本")
        print("="*60)
        print("用法：")
        print("  # 发送文本消息")
        print("  python main.py <聊天名称> <消息内容>")
        print()
        print("  # 发送文件/图片")
        print("  python main.py <聊天名称> <文件路径> --file")
        print()
        print("示例：")
        print("  python main.py 文件传输助手 测试消息")
        print("  python main.py 张三 C:\\image.png --file")
        print("="*60)
        sys.exit(1)
    
    if not check_scripts():
        sys.exit(1)
    
    chat_name = sys.argv[1]
    
    if '--file' in sys.argv:
        file_index = sys.argv.index('--file')
        if file_index > 2:
            file_path = sys.argv[2]
            success = send_file(chat_name, file_path)
        else:
            print("[ERROR] 请提供文件路径")
            sys.exit(1)
    else:
        message = ' '.join(sys.argv[2:])
        add_signature = '--no-signature' not in message
        message = message.replace(' --no-signature', '')
        success = send_text(chat_name, message, add_signature)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
