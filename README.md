# Random Decision - 随机决策工具

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

一个基于 PyQt6 开发的桌面应用程序，帮助用户通过随机算法做出决策。

## ✨ 功能特性

- 🎯 **项目化管理**：创建、编辑、删除不同的决策项目
- 📝 **灵活选项**：每个项目支持任意数量的决策选项
- 🎲 **智能随机**：采用加权投票算法确保公平随机选择
- 💾 **本地存储**：所有项目数据自动保存到本地
- 🎨 **直观界面**：简洁明了的用户界面，操作简单
- 🚀 **内置模板**：提供抛硬币、掷骰子等常用决策模板

## 📋 系统要求

- **操作系统**：Windows 7/8/10/11
- **Python版本**：Python 3.8 或更高版本
- **内存**：至少 512MB RAM
- **硬盘空间**：至少 10MB 可用空间

## 🛠️ 安装步骤

### 方法一：直接运行（推荐）

1. 确保已安装 Python 3.8+，可从 [python.org](https://www.python.org/) 下载
2. 安装依赖包：
   ```bash
   pip install PyQt6
   ```
3. 下载 `random_decision.py` 文件
4. 运行程序：
   ```bash
   python random_decision.py
   ```

### 方法二：创建可执行文件

1. 安装 PyInstaller：
   ```bash
   pip install pyinstaller
   ```
2. 打包为可执行文件：
   ```bash
   pyinstaller --onefile --windowed --icon=rdec.ico random_decision.py
   ```
3. 在 `dist` 文件夹中找到生成的可执行文件

## 📖 使用指南

### 基本操作

1. **创建新项目**
   - 在左侧"新建项目"框中输入项目名称
   - 点击"创建项目"按钮
   
2. **编辑选项**
   - 在左侧列表中选择项目
   - 在右侧文本框中输入选项（每行一个）
   - 修改自动保存

3. **执行决策**
   - 选择要决策的项目
   - 点击"开始随机决策"按钮
   - 查看决策结果

### 内置决策模板

程序默认包含三个常用决策模板：
- **01决策**：在 0 和 1 之间随机选择
- **掷骰子**：模拟掷骰子结果（1-6）
- **抛硬币**：模拟抛硬币结果（正/反）

### 数据管理

- 项目数据自动保存在 `%LOCALAPPDATA%\My_Folder\random_decision\log.RDec`
- 支持项目删除和清空所有项目
- 数据以 JSON 格式存储，便于备份和迁移

## 🔧 技术细节

### 随机算法

程序采用加权投票算法确保随机性：
- 投票次数 = 3 × 选项数量 + 1
- 每个选项初始票数为 0
- 进行多次随机投票，统计每个选项获得的票数
- 选择获得票数最多的选项作为最终结果

### 文件结构

```
random_decision.py          # 主程序文件
rdec.ico                   # 程序图标（需要单独提供）
```

### 依赖库

- **PyQt6**：GUI 框架
- **random**：Python 标准库，随机数生成
- **json**：Python 标准库，数据序列化
- **subprocess**：Python 标准库，系统命令执行
- **os/sys**：Python 标准库，系统操作

## 🚀 开发说明

### 代码结构

- `RandomDecision` 类：主窗口类，管理所有界面元素和业务逻辑
- `get_random_choice()` 函数：核心随机算法
- `get_local_appdata_path()` 函数：获取 Windows 系统路径
- `do_one_cmd()` 函数：执行系统命令

### 扩展开发

如需添加新功能，建议：

1. **添加新组件**：在 `set_ui()` 方法中扩展界面布局
2. **修改算法**：调整 `get_random_choice()` 函数
3. **增加数据字段**：修改 `log_content` 结构并更新相关方法

## 📝 注意事项

1. **数据安全**：程序会定期保存数据，退出前请确保程序正常关闭
2. **选项去重**：重复的选项会被自动过滤
3. **空选项**：空行不会参与决策
4. **系统兼容性**：目前仅支持 Windows 系统

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这个项目：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 👨‍💻 作者

**[NightShadow]** - 初始作者

- 邮箱：[1655056220@qq.com]

## 🙏 致谢

感谢所有为这个项目提供建议和反馈的用户！

---


**版本**：1.0.0  
**最后更新**：2026年2月6日