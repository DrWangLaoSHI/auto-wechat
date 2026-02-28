# WeChat Automation - 微信自动化技能

🤖 Windows 微信客户端自动化技能，支持消息发送、文件传输、聊天窗口管理。

**版本：** v2.0.0（完整版 - 每个脚本可独立运行）

---

## 🚀 快速开始

### ⚠️ 重要提示

**本技能需要配置微信快捷键！**

**默认快捷键：** `Ctrl+Alt+S`（打开/关闭微信主面板）

**安装后请：**
1. 打开微信 → 设置 → 快捷键
2. 配置「打开/关闭微信主面板」为 `Ctrl+Alt+S`
3. 测试快捷键是否有效

**如需修改快捷键，可对 AI 说：**
> "修改微信快捷键为 Ctrl+Alt+X"

### 安装方式

#### 方式 1：Git 克隆

```bash
git clone https://github.com/DrWangLaoSHI/auto-wechat.git
cp -r auto-wechat/skills/* <workspace>/skills/
```

#### 方式 2：OpenClaw Skills CLI

```bash
npx skills add github.com/DrWangLaoSHI/auto-wechat
```

#### 方式 3：手动复制

1. 下载本仓库
2. 将 `skills/` 目录复制到 `workspace/skills/`

---

## 📖 使用方式

### 自然对话（推荐）

**直接对 AI 说即可，AI 会自动调用技能：**

```
"给文件传输助手发个消息，说测试一下"
"把这张截图发到项目群"
"唤醒微信"
"打开张三的聊天窗口"
"给李四发个文件"
```

### 命令行调用

```bash
# 通过统一入口
python main.py 文件传输助手 测试消息
python main.py 文件传输助手 C:\image.png --file

# 直接调用发送脚本（完整流程，可独立运行）
python send_message.py 文件传输助手 你好
python send_file.py 文件传输助手 C:\image.png
```

---

## 📁 文件结构

```
wechat-automation/
├── README.md                     # 本文件
├── LICENSE                       # MIT 开源协议
├── CONFIG.md                     # 微信快捷键配置指南
└── skills/
    └── wechat/
        ├── SKILL.md              # 技能文档
        └── scripts/
            ├── main.py           # 统一入口（可选）
            ├── wake.py           # 唤醒微信（被调用）
            ├── search_chat.py    # 搜索聊天（被调用）
            ├── send_message.py   # 发送文本（完整流程）
            └── send_file.py      # 发送文件（完整流程）
```

**说明：**
- `send_message.py` 和 `send_file.py` 是完整流程脚本，可独立运行
- `wake.py` 和 `search_chat.py` 是基础组件，被发送脚本调用
- `main.py` 是统一入口，根据参数调用对应脚本（可选使用）

---

## 🔧 环境要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 |
| Python | 3.8+ |
| 微信 | PC 版已安装并登录 |
| 快捷键 | `Ctrl+Alt+W`（微信中配置） |
| 依赖库 | `pyautogui`, `pyperclip` |

### 安装依赖

```bash
pip install pyautogui pyperclip
```

---

## 💡 使用示例

### 示例 1：发送日常消息

**对 AI 说：**
> "给文件传输助手发个消息，说今天天气不错"

### 示例 2：发送截图

**对 AI 说：**
> "把这张截图发到文件传输助手"

### 示例 3：唤醒微信

**对 AI 说：**
> "唤醒微信"

### 示例 4：打开聊天窗口

**对 AI 说：**
> "打开文件传输助手的聊天窗口"

### 示例 5：发送文件

**对 AI 说：**
> "把这个文档发给张三"

---

## ⚠️ 注意事项

1. **微信版本** - 仅支持 Windows PC 版微信
2. **登录状态** - 微信必须已登录
3. **聊天名称** - 必须准确，支持模糊搜索
4. **发送频率** - 避免高频发送，防止被限制
5. **文件大小** - 微信限制通常 100MB 以内

---

## 🔒 安全说明

- 本技能仅模拟键盘/鼠标操作
- 不会读取或存储聊天内容
- 不会修改微信配置或数据
- 所有操作在本地完成

---

## 🐛 故障排除

### 快捷键无响应

**解决：**
1. 打开微信 → 设置 → 快捷键
2. 确认「打开/关闭微信主面板」快捷键为 `Ctrl+Alt+W`
3. 测试快捷键是否有效

### 微信未唤醒

确保微信已安装并登录，检查任务栏是否有微信图标。

### 消息未发送

1. 确认聊天窗口已打开
2. 确认光标已聚焦到输入框
3. 检查微信是否正常响应

### 文件发送失败

1. 检查文件路径是否正确（使用绝对路径）
2. 确认文件大小不超过限制
3. 确认文件格式微信支持

---

## 📝 更新日志

### v2.0.0 (2026-02-28)

- ✅ 整合 4 个分散技能为统一 `wechat/` 目录
- ✅ 新增统一入口脚本 `main.py`
- ✅ 简化脚本命名（wake.py, search_chat.py 等）
- ✅ 删除冗余独立脚本

### v2.0.1 (2026-02-28)

- ✅ `send_message.py` 和 `send_file.py` 改为完整流程（可独立运行）
- ✅ 修复 `send_file.py` 漏掉复制文件的 bug
- ✅ 默认快捷键改为 `Ctrl+Alt+S`
- ✅ 每个发送脚本内部调用 `wake.py` + `search_chat.py`

### v1.0.0 (2026-02-25)

- ✅ 初始版本（分散的 4 个技能目录）

---

## 📄 开源协议

MIT License

---

## 👥 作者

王老师 AI 助理 - 小虎 🐯

---

## 🔗 相关链接

- **GitHub 仓库：** https://github.com/DrWangLaoSHI/auto-wechat
- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [ClawHub 技能市场](https://clawhub.com)
