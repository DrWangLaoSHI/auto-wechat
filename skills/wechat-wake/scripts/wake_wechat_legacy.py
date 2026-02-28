#!/usr/bin/env python3
"""
微信唤醒脚本
功能：唤醒微信窗口到最前，并确认状态
"""

import pyautogui
import mss
import screeninfo
import cv2
import numpy as np
import time
import os
import sys
from datetime import datetime

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True

def get_template_path():
    """获取微信图标模板路径"""
    # 尝试多个可能的位置
    paths = [
        'wechat_icon.png',
        os.path.join(os.path.dirname(__file__), 'wechat_icon.png'),
        os.path.join(os.path.dirname(__file__), '..', 'wechat_icon.png'),
    ]
    for path in paths:
        if os.path.exists(path):
            return path
    return None

def capture_screens():
    """截取所有屏幕"""
    monitors = screeninfo.get_monitors()
    screenshots = []
    
    with mss.mss() as sct:
        for i, mon in enumerate(monitors):
            monitor = {"left": mon.x, "top": mon.y, "width": mon.width, "height": mon.height}
            screenshot = sct.grab(monitor)
            screenshots.append((i, screenshot, mon))
    
    return screenshots

def check_wechat_visible(screenshots):
    """检查截图中微信是否可见"""
    template_path = get_template_path()
    if template_path is None:
        print("      [WARN] 微信图标模板未找到")
        return False, None
    
    template = cv2.imread(template_path)
    if template is None:
        print("      [WARN] 无法加载模板文件")
        return False, None
    
    best_screen = None
    best_confidence = 0
    
    for i, screenshot, mon in screenshots:
        screen = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        if max_val > best_confidence and max_val >= 0.7:
            best_confidence = max_val
            best_screen = i
    
    if best_screen is not None:
        return True, best_screen
    else:
        return False, None

def wake_wechat():
    """唤醒微信"""
    print("      正在唤醒微信 (Ctrl+Alt+X)...")
    pyautogui.hotkey('ctrl', 'alt', 'x')
    time.sleep(3)

def main():
    """主函数"""
    print("="*60)
    print("微信唤醒")
    print("="*60)
    
    # 步骤 1: 截图
    print("\n[1/3] 正在截图...")
    screenshots = capture_screens()
    print(f"      已截取 {len(screenshots)} 个屏幕")
    
    # 步骤 2: 检查微信是否在最前
    print("\n[2/3] 检查微信状态...")
    wechat_visible, screen_idx = check_wechat_visible(screenshots)
    
    if wechat_visible:
        print(f"      [OK] 微信已在最前（屏幕 {screen_idx}）")
    else:
        print("      [WARN] 微信不在最前")
        print("\n[3/3] 唤醒微信...")
        wake_wechat()
        
        # 再次确认
        print("\n[4/4] 确认唤醒结果...")
        screenshots = capture_screens()
        wechat_visible, screen_idx = check_wechat_visible(screenshots)
        
        if wechat_visible:
            print(f"      [OK] 微信唤醒成功（屏幕 {screen_idx}）")
        else:
            print("      [WARN] 微信唤醒失败")
    
    # 结果
    print("\n" + "="*60)
    if wechat_visible:
        print("[完成] 微信已唤醒到最前")
        print(f"       位置：屏幕 {screen_idx}")
        return 0
    else:
        print("[失败] 未能确认微信在最前")
        return 1

if __name__ == '__main__':
    sys.exit(main())
