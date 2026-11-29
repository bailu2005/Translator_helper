# 上架检查清单

## 已准备

- [x] Chrome 包：`.output/translator-helper-0.2.1-chrome.zip`
- [x] Firefox 包：`.output/translator-helper-0.2.1-firefox.zip`
- [x] Firefox 源码包：`.output/translator-helper-0.2.1-sources.zip`
- [x] 扩展图标：`public/icon/16.png`、`32.png`、`48.png`、`128.png`
- [x] 商店图标：`store/chrome-icon-128.png`、`store/edge-logo-300.png`
- [x] 图标预览：`store/icon-preview.png`
- [x] 商店文案：`store/listing-zh.md`
- [x] 审核说明：`store/reviewer-notes.md`
- [x] 隐私政策：`docs/PRIVACY.md`
- [x] 隐私政策商店 URL：暂用 GitHub blob；稳定后可换自定义域名
- [x] 截图 1280×800（5 张，`store/screenshots/`）
- [ ] Chrome 小宣传图 440×280（可选）
- [ ] 开发者账号（Edge / Chrome / Firefox）

## 截图清单

建议使用仓库 `test-pages/index.html` 或自制示例图，不要使用有版权的漫画截图。

1. 主流程：漫画页面框选 + 侧边栏原文/译文
2. 学习卡：词汇/语法展开
3. 生词本：搜索与导出
4. 设置页：翻译源、术语表、界面语言
5. 历史记录：缩略图与关联译文

要求：

- 优先 1280×800 PNG
- 不出现 API Key
- 不展示未实现功能（自动气泡检测、GPU）
- 图片内容清晰，能看出扩展在做什么

## 提交流程

1. Edge Add-ons：上传 Chrome zip
2. Chrome Web Store：上传 Chrome zip
3. Firefox AMO：上传 Firefox zip + sources zip，附 `store/reviewer-notes.md` 的构建说明

## 商店文案字段

- 名称：Translator Helper
- 简介：见 `store/listing-zh.md`
- 详细描述：见 `store/listing-zh.md`
- 分类：Productivity / Tools
- 支持 URL：https://github.com/bailu2005/Translator_helper/issues
- 主页 URL：https://github.com/bailu2005/Translator_helper
- 隐私政策：见 `store/listing-zh.md`

## 提交后

- [ ] 审核通过后更新 README 商店链接
- [ ] 介绍页加入安装按钮
- [ ] 下次更新提升版本号并重新打包
