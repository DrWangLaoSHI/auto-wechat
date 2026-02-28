---
name: wechat-send-file
description: 微信文件/图片发送技能。在已打开的聊天窗口中发送文件或图片。
---

# WeChat Send File - 微信发送文件/图片

## 功能

在当前打开的微信聊天窗口中发送文件或图片。

**前提条件：** 聊天窗口已打开，光标已聚焦到输入框。

## 何时使用

- 微信搜索聊天后的下一步
- 需要自动发送微信文件/图片时
- 截图、文档、照片等文件传输

## 使用方式

### 自然语言触发

- "发送图片到文件传输助手"
- "微信发个文件给张三"
- "把截图发到微信群"

### 命令触发

```
/wechat-send-file <聊天名称> <文件路径>
```

### 示例

```bash
# 发送图片
python scripts/send_file.py 文件传输助手 C:\Users\Wang\Desktop\test.png

# 发送文档
python scripts/send_file.py 张三 C:\Users\Wang\Documents\report.pdf
```

## 工作流程

```
1. 确认输入框已聚焦
   ↓
2. 使用 PowerShell Set-Clipboard 复制文件到剪贴板
   ↓
3. Ctrl+V 粘贴到输入框
   ↓
4. 按 Enter 发送
   ↓
5. 确认发送成功
```

## 脚本说明

### scripts/send_file.py

**功能：** 发送文件/图片主脚本

**执行方式：**
```bash
python scripts/send_file.py <聊天名称> <文件路径>
```

**参数：**
- `聊天名称` - 目标聊天窗口名称
- `文件路径` - 要发送的文件绝对路径

**返回值：**
- `0` - 发送成功
- `1` - 发送失败

**依赖：**
- Python 3.8+
- pyautogui
- PowerShell（Windows 内置）

## 技术原理

使用 PowerShell 的 `Set-Clipboard -Path` 命令复制文件到剪贴板，然后模拟 Ctrl+V 粘贴到微信输入框。

**优势：**
- 支持任意文件类型（图片、文档、压缩包等）
- 不需要微信 API
- 纯本地操作，安全

## 环境要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows |
| Python | 3.8+ |
| 微信 | PC 版已打开，聊天窗口已激活 |
| 依赖库 | pyautogui |
| PowerShell | Windows 内置 |

## 故障排除

### 文件未发送

1. 确认聊天窗口已打开
2. 确认光标已聚焦到输入框
3. 检查文件路径是否正确

### 文件太大

微信有文件大小限制（通常 100MB），超大文件会发送失败。

### 文件格式不支持

微信支持常见格式（图片、文档、压缩包等），特殊格式可能被拦截。

## 完整微信自动化流程

本技能是微信自动化的第三步，完整流程需要按顺序调用三个技能：

### 调用顺序（必须）

```
1. wechat-wake          → 唤醒微信
2. wechat-search-chat   → 搜索并打开聊天窗口
3. wechat-send-file     → 发送文件（本技能）
   或
3. wechat-send-message  → 发送消息
```

### 使用通用入口脚本（推荐）

```bash
# 发送文件/图片
python skills/wechat-automation/scripts/main.py 文件传输助手 C:\image.png --file
```

### 手动分步调用

```bash
# 步骤 1: 唤醒微信
python skills/wechat-wake/scripts/wake_wechat.py

# 步骤 2: 搜索聊天窗口
python skills/wechat-search-chat/scripts/search_chat.py 文件传输助手

# 步骤 3: 发送文件（本技能）
python skills/wechat-send-message/scripts/send_file.py 文件传输助手 C:\image.png
```

### 注意事项

1. **前提条件** - 必须先打开聊天窗口，本脚本只负责发送
2. **文件路径** - 必须使用绝对路径
3. **文件大小** - 微信限制通常 100MB 以内

## 安全说明

- 本技能仅模拟键盘操作
- 不会读取文件内容
- 不会修改微信配置

## 相关技能

- `wechat-wake` - 微信唤醒（前置步骤）
- `wechat-search-chat` - 搜索聊天窗口（前置步骤）
- `wechat-send-message` - 发送消息（替代方案）
- `wechat-automation` - 微信自动化主流程（通用入口）
