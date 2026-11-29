# Reviewer Notes / 审核说明

## 功能说明

Translator Helper 用于把用户手动框选的日文漫画 / 图片文字翻译成中文。

- 不需要登录或账号
- 不包含云同步、广告、分析或远程配置
- 所有 JavaScript / WASM 随扩展打包，不使用远程代码

## 如何测试

1. 加载扩展
2. 打开任意包含图片或漫画的网页；也可以使用仓库中的 `test-pages/index.html`
3. 点击扩展图标，打开侧边栏
4. 点击「开始框选」
5. 在文字区域拖拽框选
6. 侧边栏显示日文原文与中文译文
7. 点击「生成学习卡」或「本地分词」
8. 点击「加入生词本」，在设置页的生词本标签查看

## 可选依赖说明

- 本地 manga-ocr 服务（`http://127.0.0.1:8765`）是可选的，审核环境无需安装
- 未启动本地服务时，扩展会自动回退到内置 Tesseract.js，仍可完成 OCR
- LLM 是可选的；未配置时翻译会自动尝试 Chrome 内置翻译或 MyMemory
- 审核不需要 API Key

## 权限说明

- `<all_urls>`：漫画图片可能来自任意网站；需要读取跨域图片像素、视口截图兜底、访问本机 OCR 服务与用户配置的翻译接口
- `scripting` / `activeTab`：用户主动触发后注入框选脚本
- `sidePanel`：显示侧边栏结果
- `storage`：本地保存设置、术语表、生词本、缓存
- `contextMenus`：右键菜单入口

## Firefox 源码构建

上传到 AMO 的源码 zip 由以下命令生成：

```bash
git archive --format=zip --output=translator-helper-0.2.1-sources.zip HEAD
```

构建环境与命令：

```text
Node.js 22
npm ci
npm run setup:ocr
npm run build:firefox
```

构建输出目录：`.output/firefox-mv2`

## 已知限制

- 当前版本需要手动框选，没有自动气泡检测
- 本地 manga-ocr 服务需要用户自行启动；未启动时使用 Tesseract 回退
- 免费翻译源可能限流

## 联系

GitHub Issues: https://github.com/bailu2005/Translator_helper/issues
