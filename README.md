# WeChat Automation Skills - 微信自动化技能套件

🤖 完整的 Windows 微信客户端自动化技能套件，支持消息发送、文件传输、聊天窗口管理。

---

## 📦 套件包含

| 技能 | 功能 | 说明 |
|------|------|------|
| `wechat-wake` | 微信唤醒 | 自动唤醒微信窗口到屏幕最前方 |
| `wechat-search-chat` | 搜索聊天 | 使用快捷键搜索并打开指定聊天窗口 |
| `wechat-send-message` | 发送消息 | 在已打开的聊天窗口中发送文本消息 |
| `wechat-send-file` | 发送文件 | 在已打开的聊天窗口中发送文件/图片 |
| `wechat-automation` | 通用入口 | 整合以上技能的统一入口脚本 |

---

## 🚀 快速开始

### ⚠️ 重要提示

**本技能需要配置微信快捷键！**

**默认快捷键：** `Ctrl+Alt+W`（打开/关闭微信主面板）

**安装后请：**
1. 打开微信 → 设置 → 快捷键
2. 配置「打开/关闭微信主面板」为 `Ctrl+Alt+W`
3. 测试快捷键是否有效

**如需修改快捷键，可对 AI 说：**
> "修改微信快捷键为 Ctrl+Alt+X"

### 安装方式

#### 方式 1：Git 克隆

```bash
# 1. 下载技能包
git clone https://github.com/<username>/wechat-automation-skills.git

# 2. 复制技能到 workspace
cp -r wechat-automation-skills/skills/* <workspace>/skills/
```

#### 方式 2：OpenClaw Skills CLI

```bash
npx skills add <github-username>/wechat-automation-skills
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

**AI 会自动：**
1. 唤醒微信（如果需要）
2. 搜索聊天窗口
3. 发送消息或文件

**无需手动运行脚本！**

---

## 📋 完整调用流程

微信自动化需要按**严格顺序**调用三个技能：

```
┌─────────────────┐
│  1. wechat-wake │  唤醒微信窗口
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│  2. wechat-search   │  搜索并打开聊天窗口
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  3. wechat-send     │  发送消息或文件
└─────────────────────┘
```

**注意：** 顺序不能颠倒，每个步骤之间需要 1-2 秒等待时间。

---

## 🔧 环境要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 |
| Python | 3.8+ |
| 微信 | PC 版已安装并登录 |
| 快捷键 | **默认** `Ctrl+Alt+W`（微信中配置） |
| 依赖库 | `pyautogui`, `pyperclip`, `playwright` |

### 安装依赖

```bash
pip install pyautogui pyperclip playwright
playwright install chromium
```

---

## 📁 文件结构

```
wechat-automation-skills/
├── README.md                     # 本文件
├── LICENSE                       # 开源协议
├── CONFIG.md                     # ⚠️ 微信快捷键配置指南（必读）
├── skills/                       # 技能目录
│   ├── wechat-wake/
│   │   ├── SKILL.md
│   │   └── scripts/
│   │       └── wake_wechat.py
│   ├── wechat-search-chat/
│   │   ├── SKILL.md
│   │   └── scripts/
│   │       └── search_chat.py
│   ├── wechat-send-message/
│   │   ├── SKILL.md
│   │   ├── SKILL-SEND-FILE.md
│   │   └── scripts/
│   │       ├── send_message.py
│   │       └── send_file.py
│   └── wechat-automation/
│       ├── SKILL.md
│       └── scripts/
│           └── main.py           # 通用入口
└── examples/                     # 使用示例（可选）
```
```

---

## 💡 使用示例

**通过自然对话与 AI 交互即可，无需直接运行脚本。**

### 示例 1：发送日常消息

**对 AI 说：**
> "给文件传输助手发个消息，说今天天气不错"

**AI 会自动调用微信技能发送。**

### 示例 2：发送截图

**对 AI 说：**
> "把这张截图发到文件传输助手"

**AI 会自动识别图片并发送。**

### 示例 3：唤醒微信

**对 AI 说：**
> "唤醒微信"

### 示例 4：打开聊天窗口

**对 AI 说：**
> "打开文件传输助手的聊天窗口"
> "找一下张三的聊天"

### 示例 5：发送文件

**对 AI 说：**
> "把这个文档发给张三"
> "把这张图片发到项目群"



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

**原因：** 微信快捷键未配置或与默认值不同

**解决：**
1. 打开微信 → 设置 → 快捷键
2. 确认「打开/关闭微信主面板」快捷键
3. 如果是其他快捷键，可对 AI 说："修改微信快捷键为 [你的快捷键]"
4. 或修改脚本：`skills/wechat-wake/scripts/wake_wechat.py`

### 微信未唤醒

确保微信已安装并登录，检查任务栏是否有微信图标。

### 搜索结果为空

1. 确认聊天名称准确
2. 检查是否有该聊天对象
3. 尝试手动搜索确认名称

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

### v1.0.0 (2026-02-28)

- ✅ 初始版本发布
- ✅ wechat-wake 微信唤醒
- ✅ wechat-search-chat 聊天窗口搜索
- ✅ wechat-send-message 消息发送
- ✅ wechat-send-file 文件发送
- ✅ wechat-automation 通用入口

---

## 📄 开源协议

MIT License

---

## 👥 作者

王老师 AI 助理 - 小虎 🐯

---

## 🔗 相关链接

- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [ClawHub 技能市场](https://clawhub.com)
- [OpenClaw GitHub](https://github.com/openclaw/openclaw)
