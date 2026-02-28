#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信自动化 - 通用入口脚本

功能：整合 wechat-wake、wechat-search-chat、wechat-send-message/send_file
用法：
    # 发送文本消息
    python main.py 文件传输助手 测试消息
    
    # 发送文件/图片
    python main.py 文件传输助手 C:/path/to/file.png --file
    
    # 不添加签名后缀
    python main.py 文件传输助手 测试消息 --no-signature
"""

import sys
import os
import subprocess
import time

# 获取当前脚本所在目录
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))

# 微信技能路径
WECHAT_WAKE = os.path.join(WORKSPACE_ROOT, 'wechat-wake/scripts/wake_wechat.py')
WECHAT_SEARCH = os.path.join(WORKSPACE_ROOT, 'wechat-search-chat/scripts/search_chat.py')
WECHAT_SEND_MSG = os.path.join(WORKSPACE_ROOT, 'wechat-send-message/scripts/send_message.py')
WECHAT_SEND_FILE = os.path.join(WORKSPACE_ROOT, 'wechat-send-message/scripts/send_file.py')


def check_scripts():
    """检查所需脚本是否存在"""
    missing = []
    if not os.path.exists(WECHAT_WAKE):
        missing.append('wechat-wake')
    if not os.path.exists(WECHAT_SEARCH):
        missing.append('wechat-search-chat')
    if not os.path.exists(WECHAT_SEND_MSG):
        missing.append('wechat-send-message')
    
    if missing:
        print("[ERROR] 缺少以下技能目录：" + ", ".join(missing))
        print("      请确保微信技能已正确安装在 skills/ 目录下")
        return False
    return True


def send_text(chat_name, message, add_signature=True):
    """
    发送文本消息
    
    Args:
        chat_name: 聊天名称（如"文件传输助手"）
        message: 消息内容
        add_signature: 是否添加签名
    """
    print("="*60)
    print("微信自动化 - 发送文本消息")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print(f"消息内容：{message[:50]}...")
    print("="*60)
    
    # 步骤 1: 唤醒微信
    print("\n[步骤 1/4] 唤醒微信...")
    result = subprocess.run([sys.executable, WECHAT_WAKE], capture_output=True, text=True)
    if result.returncode != 0:
        print("[WARN] 唤醒微信失败，继续尝试...")
    time.sleep(1)
    
    # 步骤 2: 搜索并打开聊天窗口
    print(f"\n[步骤 2/4] 搜索'{chat_name}'...")
    result = subprocess.run([sys.executable, WECHAT_SEARCH, chat_name], 
                          capture_output=True, text=True)
    if result.returncode != 0:
        print("[ERROR] 搜索聊天窗口失败")
        print(result.stderr)
        return False
    time.sleep(2)
    
    # 步骤 3: 发送消息
    print(f"\n[步骤 3/4] 发送消息到'{chat_name}'...")
    cmd = [sys.executable, WECHAT_SEND_MSG, message]
    if not add_signature:
        cmd.append('--no-signature')
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print("[ERROR] 发送消息失败")
        print(result.stderr)
        return False
    
    # 完成
    print(f"\n[步骤 4/4] 完成")
    print("="*60)
    print("[OK] 消息已发送到：" + chat_name)
    print("="*60)
    return True


def send_file(chat_name, file_path):
    """
    发送文件/图片
    
    Args:
        chat_name: 聊天名称
        file_path: 文件路径
    """
    print("="*60)
    print("微信自动化 - 发送文件/图片")
    print("="*60)
    print(f"目标聊天：{chat_name}")
    print(f"文件路径：{file_path}")
    print("="*60)
    
    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"[ERROR] 文件不存在：{file_path}")
        return False
    
    # 步骤 1: 唤醒微信
    print("\n[步骤 1/4] 唤醒微信...")
    result = subprocess.run([sys.executable, WECHAT_WAKE], capture_output=True, text=True)
    if result.returncode != 0:
        print("[WARN] 唤醒微信失败，继续尝试...")
    time.sleep(1)
    
    # 步骤 2: 搜索并打开聊天窗口
    print(f"\n[步骤 2/4] 搜索'{chat_name}'...")
    result = subprocess.run([sys.executable, WECHAT_SEARCH, chat_name], 
                          capture_output=True, text=True)
    if result.returncode != 0:
        print("[ERROR] 搜索聊天窗口失败")
        print(result.stderr)
        return False
    time.sleep(2)
    
    # 步骤 3: 发送文件
    print(f"\n[步骤 3/4] 发送文件到'{chat_name}'...")
    result = subprocess.run([sys.executable, WECHAT_SEND_FILE, chat_name, file_path], 
                          capture_output=True, text=True)
    
    if result.returncode != 0:
        print("[ERROR] 发送文件失败")
        print(result.stderr)
        return False
    
    # 完成
    print(f"\n[步骤 4/4] 完成")
    print("="*60)
    print("[OK] 文件已发送到：" + chat_name)
    print("="*60)
    return True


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
    
    # 检查依赖脚本
    if not check_scripts():
        sys.exit(1)
    
    # 解析参数
    chat_name = sys.argv[1]
    
    # 检查是否是文件发送
    if '--file' in sys.argv:
        file_index = sys.argv.index('--file')
        if file_index > 2:
            file_path = sys.argv[2]  # 聊天名称后的第一个参数是文件路径
            success = send_file(chat_name, file_path)
        else:
            print("[ERROR] 请提供文件路径")
            sys.exit(1)
    else:
        # 文本消息 - 收集所有剩余参数作为消息内容
        message = ' '.join(sys.argv[2:])
        add_signature = '--no-signature' not in message
        message = message.replace(' --no-signature', '')
        success = send_text(chat_name, message, add_signature)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
