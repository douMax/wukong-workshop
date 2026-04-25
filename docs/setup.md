# 环境安装

## 1. Python 环境安装 <Badge type="info" text="3.11+" />

### 1.1 Windows

1. 前往 [python.org/downloads](https://www.python.org/downloads/) 下载最新安装包（`.exe`）
2. 运行安装程序

::: warning 关键步骤
安装界面底部务必勾选 **"Add Python to PATH"**，否则终端无法识别 `python` 命令
:::

3. 打开命令提示符（`Win + R` → 输入 `cmd`），验证安装：

```bash
python --version
# 应输出 Python 3.11.x 或更高

pip --version
```

### 1.2 macOS

**方式 A：官网安装** <Badge type="tip" text="推荐新手" />

1. 前往 [python.org/downloads/macos](https://www.python.org/downloads/macos/) 下载 `.pkg` 文件，双击安装
2. 安装完成后，打开 Finder 进入 `/Applications/Python 3.x/` 目录，双击运行 `Install Certificates.command`（安装根证书，否则后续使用 `pip` 或网络请求可能报 SSL 错误）

**方式 B：Homebrew 安装** <Badge type="tip" text="推荐有经验用户" />

如果尚未安装 Homebrew，先在终端中运行：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

然后安装 Python：

```bash
brew install python
```

::: tip
macOS 上请使用 `python3` 和 `pip3`。系统自带的 `python` 可能指向旧版 Python 2（或不存在）
:::

安装完成后打开终端验证：

```bash
python3 --version
# 应输出 Python 3.11.x 或更高

pip3 --version
```

### 1.3 安装依赖库

```bash
pip install numpy pandas matplotlib nltk scikit-learn gensim vaderSentiment networkx jieba
```

验证安装：

```bash
python -c "import numpy, pandas, matplotlib; print('安装成功 ✓')"
```

::: tip
这里如果没有一次性安装完全也没关系，后续编写分析脚本时可以根据需要再安装对应的库。
:::

---

## 2. VS Code 安装

[Visual Studio Code](https://code.visualstudio.com/) 是一款轻量但功能强大的代码编辑器，支持丰富的插件生态，是本 Workshop 的主要开发工具。

如果你已有其他偏好的编辑器，也可以使用以下替代方案：
- [Cursor](https://www.cursor.com/) — 内置 AI 功能的代码编辑器（基于 VS Code）
- [Trae](https://www.trae.ai/) — 字节跳动推出的 AI IDE（基于 VS Code）

### 2.1 Windows

1. 前往 [code.visualstudio.com/download](https://code.visualstudio.com/download) 下载 Windows 版
2. 运行安装程序，推荐勾选：添加到 PATH、注册为文件编辑器、添加右键菜单
3. 启动 VS Code，按 `` Ctrl + ` ``（反引号）打开集成终端

### 2.2 macOS

1. 前往 [code.visualstudio.com/download](https://code.visualstudio.com/download) 下载 macOS 版

::: warning 注意区分芯片
M 系列芯片选 **Apple Silicon**，Intel 芯片选 **Intel**。不确定可查看：苹果菜单 → 关于本机
:::

2. 解压 zip，将 `Visual Studio Code.app` 拖入 `/Applications`
3. （推荐）安装命令行工具：打开 VS Code → `Cmd + Shift + P` → 搜索 "Shell Command" → 点击 **Install 'code' command in PATH**

---

## 3. AI Agent 配置

以下两种方案任选其一：

### 3.1 Copilot（VS Code 内置） <Badge type="tip" text="开箱即用" />

VS Code 内置的 AI 助手，无需额外插件，注册 GitHub 账号即可免费使用。

1. 打开 VS Code，点击左下角账户图标，登录 GitHub Copilot 免费版
2. 登录后按 `Ctrl/Cmd + Shift + I` 打开 Copilot Chat 面板

### 3.2 Cline + 自有 API <Badge type="info" text="更灵活" />

Cline 是一个 autonomous agent 插件，能自主运行命令、检测错误并尝试修正，适合多步骤自动化任务。

1. 在 VS Code 扩展面板搜索 `Cline`，点击 Install（[Marketplace 链接](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev)）
2. 获取 API Key（任选一个 provider）：
   - **OpenRouter**：前往 [openrouter.ai](https://openrouter.ai) 注册 → API Keys 页面创建免费 Key
   - **DeepSeek**：前往 [platform.deepseek.com](https://platform.deepseek.com) 注册 → 创建 API Key
3. 打开 Cline 面板，点击右上角的 ⚙️ 齿轮按钮进入设置，选择对应的 provider（`openrouter` 或 `deepseek`），粘贴 API Key 并保存。连接状态显示为 **Connected** 即配置成功

---

## 4. 常见问题

| 问题                            | 解决方案                                                           |
| ------------------------------- | ------------------------------------------------------------------ |
| `python` 不识别（Windows）      | 重新运行安装程序 → Modify → 勾选 "Add Python to PATH" → 重启终端   |
| VS Code 找不到 Python 解释器    | `Ctrl/Cmd+Shift+P` → "Python: Select Interpreter" → 选择已安装版本 |
| macOS 上 `python` 指向 Python 2 | 使用 `python3` 和 `pip3`                                           |
| pip 安装提示权限错误            | 命令末尾加 `--user`，如 `pip install numpy --user`                 |
| Cline 显示 "Connection failed"  | 检查 API Key 是否完整粘贴，无多余空格                              |
