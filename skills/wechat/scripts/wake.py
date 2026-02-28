#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信唤醒脚本 - Windows API 版本
功能：使用 Windows API 唤醒微信窗口到最前
"""

import ctypes
import ctypes.wintypes
import pyautogui
import time
import sys

# Windows API 常量
SW_RESTORE = 9
SW_SHOW = 5

pyautogui.PAUSE = 0.3
pyautogui.FAILSAFE = True

# 加载 Windows API 库
user32 = ctypes.windll.user32

# 定义 WNDENUMPROC 回调函数类型
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.wintypes.BOOL, ctypes.wintypes.HWND, ctypes.wintypes.LPARAM)


def get_wechat_windows():
    """获取所有微信窗口句柄"""
    wechat_windows = []
    
    def enum_callback(hwnd, lParam):
        if user32.IsWindowVisible(hwnd):
            class_name = ctypes.create_unicode_buffer(256)
            user32.GetClassNameW(hwnd, class_name, 256)
            class_name = class_name.value
            
            if 'WeChat' in class_name or 'WeChatMainWndForPC' in class_name or 'Qt51514QWindowIcon' in class_name:
                wechat_windows.append(hwnd)
        
        return True
    
    callback = WNDENUMPROC(enum_callback)
    user32.EnumWindows(callback, 0)
    
    return wechat_windows


def get_window_title(hwnd):
    """获取窗口标题"""
    title = ctypes.create_unicode_buffer(256)
    user32.GetWindowTextW(hwnd, title, 256)
    return title.value


def is_window_minimized(hwnd):
    """检查窗口是否最小化"""
    return bool(user32.IsIconic(hwnd))


def get_foreground_window():
    """获取当前前台窗口句柄"""
    return user32.GetForegroundWindow()


def set_foreground_window(hwnd):
    """设置窗口为前台"""
    return bool(user32.SetForegroundWindow(hwnd))


def show_window(hwnd, cmd):
    """显示窗口"""
    return bool(user32.ShowWindow(hwnd, cmd))


def restore_window(hwnd):
    """恢复最小化的窗口"""
    if is_window_minimized(hwnd):
        return show_window(hwnd, SW_RESTORE)
    return True


def bring_to_front(hwnd):
    """将窗口置前"""
    if not restore_window(hwnd):
        return False
    
    time.sleep(0.3)
    return set_foreground_window(hwnd)


def main():
    """主函数"""
    print("="*60)
    print("微信唤醒 - Windows API 版本")
    print("="*60)
    
    print("\n[1/5] 查找微信窗口...")
    wechat_windows = get_wechat_windows()
    
    if not wechat_windows:
        print("      [WARN] 未找到微信窗口（可能在托盘）")
        print("\n[2/5] 尝试快捷键唤醒 (ctrl+alt+s)...")
        pyautogui.hotkey('ctrl', 'alt', 's')
        time.sleep(2)
        
        wechat_windows = get_wechat_windows()
        
        if not wechat_windows:
            print("      [ERROR] 仍未找到微信窗口（微信可能未启动）")
            print("\n" + "="*60)
            print("[失败] 请先启动微信")
            print("="*60)
            return 1
        
        print("      [OK] 快捷键唤醒成功，找到微信窗口")
    
    print(f"      找到 {len(wechat_windows)} 个微信窗口")
    for i, hwnd in enumerate(wechat_windows):
        title = get_window_title(hwnd)
        print(f"      窗口 {i+1}: 句柄={hwnd}, 标题='{title}'")
    
    wechat_hwnd = wechat_windows[0]
    
    print("\n[3/6] 检查微信状态...")
    is_minimized = is_window_minimized(wechat_hwnd)
    is_foreground = (get_foreground_window() == wechat_hwnd)
    
    print(f"      是否最小化：{'是' if is_minimized else '否'}")
    print(f"      是否在前台：{'是' if is_foreground else '否'}")
    
    if is_foreground and not is_minimized:
        print("      [OK] 微信已在最前")
        print("\n" + "="*60)
        print("[完成] 微信已在最前，无需唤醒")
        print("="*60)
        return 0
    
    print("\n[4/6] 唤醒微信...")
    if is_minimized:
        print("      窗口最小化，执行恢复...")
    
    success = bring_to_front(wechat_hwnd)
    time.sleep(0.5)
    
    if not success:
        print("      [WARN] SetForegroundWindow 失败，尝试备用方案...")
        show_window(wechat_hwnd, 6)
        time.sleep(0.3)
        show_window(wechat_hwnd, SW_RESTORE)
        time.sleep(0.3)
        set_foreground_window(wechat_hwnd)
    
    print("\n[5/6] 确认唤醒结果...")
    is_foreground_after = (get_foreground_window() == wechat_hwnd)
    
    if is_foreground_after:
        title = get_window_title(wechat_hwnd)
        print(f"      [OK] 微信唤醒成功")
        print(f"      窗口标题：'{title}'")
    else:
        print("      [WARN] 微信可能仍被其他窗口遮挡")
    
    print("\n[6/6] 最终确认...")
    
    print("\n" + "="*60)
    if is_foreground_after:
        print("[完成] 微信已唤醒到最前")
        return 0
    else:
        print("[警告] 微信已恢复但可能未在最前")
        return 0


if __name__ == '__main__':
    sys.exit(main())
