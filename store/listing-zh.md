# 商店文案（简体中文）

## 基本信息

- 名称：Translator Helper
- 版本：0.2.1
- 分类：生产力 / 工具（Productivity / Tools）
- 语言：简体中文
- 主页：https://github.com/bailu2005/Translator_helper
- 支持：https://github.com/bailu2005/Translator_helper/issues
- 隐私政策（临时）：https://github.com/bailu2005/Translator_helper/blob/main/docs/PRIVACY.md
- 隐私政策（推荐）：绑定自定义域名后使用 `https://你的域名/PRIVACY.html`

## 简介（Chrome 132 字符以内）

框选日文漫画/图片文字，本地 OCR 识别并翻译成中文；支持术语表、学习卡、生词本与多语言界面。

## 详细描述

Translator Helper 是一个面向日文漫画和图片文字的浏览器翻译扩展。

在网页中的漫画对话或图片文字上拖拽框选，扩展会在本地完成 OCR 识别，再把日文翻译成简体中文，结果显示在浏览器侧边栏。

主要功能：

- 手动框选漫画气泡或图片文字，立即识别并翻译
- 本地 manga-ocr 服务优先，未启动时自动回退内置 Tesseract
- 图片默认不出本机，隐私优先
- 翻译源自动链：已配置的 LLM → Chrome 内置翻译 → MyMemory
- 支持导入术语表，保证人名、专有名词翻译一致
- 按需生成学习卡：词汇读音、词性、释义、用法、例句和语法讲解
- 生词本：去重、搜索、删除、导出 CSV / JSON
- 历史记录关联译文与学习卡，切换记录可直接回看
- 界面支持简体中文、繁體中文、English
- 提供 Chrome / Edge 与 Firefox 构建

使用说明：

1. 安装扩展后，打开任意包含日文漫画或图片文字的网页
2. 点击扩展图标或侧边栏中的「开始框选」
3. 在文字区域拖拽框选
4. 在侧边栏查看日文原文和中文译文
5. 可选：生成学习卡、加入生词本、导入术语表

说明与限制：

- 当前版本需要手动框选，不包含自动气泡检测
- 本地 manga-ocr 服务是可选项；不安装时使用 Tesseract，识别质量会下降
- 翻译质量取决于所选翻译源；免费源可能限流
- 目前未上架商店的安装方式需要手动更新扩展

隐私：

- 框选图片默认只在本机处理
- 识别出的日文文本可能发送到你在设置中配置的翻译服务（LLM / MyMemory）
- 项目方不运营收集数据的服务器，不提供账号、统计或广告
- 详细说明见隐私政策

## 权限说明

- storage：保存设置、术语表、生词本、翻译/学习缓存与历史元数据
- activeTab：用户主动触发后才激活当前页面的框选
- scripting：内容脚本未加载时注入框选脚本
- sidePanel：在浏览器侧边栏显示识别和翻译结果
- contextMenus：提供右键菜单入口
- host_permissions（<all_urls>）：漫画图片可能来自任意网站；需要读取跨域图片像素、视口截图兜底、访问本机 OCR 服务与翻译接口

## 数据披露

- 是否收集或传输用户数据：是
- 数据类型：网站内容（用户框选图片中的日文文本）
- 用途：翻译、学习卡生成、术语表匹配
- 接收方：用户配置的 LLM 服务、MyMemory、浏览器内置翻译 API
- 是否发送到开发者服务器：否
- 是否出售数据：否
- 是否包含分析/广告：否
- 是否使用远程代码：否（JS/WASM 随扩展分发）

## Single purpose

Translate Japanese manga/image text selected by the user into Chinese using local OCR and configurable translation sources.

## 更新说明（v0.2.1）

- 新增扩展图标（16/32/48/128）与商店素材
- 完善 Firefox 适配与发布流程
- 历史记录关联译文/学习卡、错误提示与多语言界面
