# 商店截图目录

把截图放在本目录：

```text
store/
  screenshots/
    01-main.png
    02-learning-card.png
    03-vocabulary.png
    04-settings.png
    05-history.png
  chrome-promo-440x280.png   （可选）
```

## 规格

- 优先尺寸：**1280 × 800**
- 格式：PNG
- 至少 3 张，建议 5 张
- Chrome 支持 1280×800 / 640×400
- Edge 支持 1280×800 / 640×480
- Firefox 建议 1280×800

## 内容建议

1. `01-main.png`：漫画页面框选 + 侧边栏日文原文/中文译文
2. `02-learning-card.png`：学习卡词汇/语法展开
3. `03-vocabulary.png`：生词本搜索、删除、导出
4. `04-settings.png`：翻译源、术语表、界面语言
5. `05-history.png`：历史记录缩略图与关联译文

## 注意

- 使用仓库 `test-pages/index.html` 或自制示例图
- 不要使用有版权的漫画截图
- 不要出现 API Key、邮箱、个人书签等隐私信息
- 不要展示未实现的功能（自动气泡检测、GPU）
- 浏览器缩放保持 100%
- 截图时保留侧边栏，让人能看出扩展在做什么

## 重新截图（推荐）

1. 打开无干扰的测试页：

   ```text
   test-pages/index.html?clean=1
   ```

2. 打开侧边栏，完成框选/翻译/学习卡等状态
3. 运行截图脚本，然后在倒计时内切换到浏览器窗口：

   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/capture-store-shot.ps1 -Out store/screenshots/01-main.png
   ```

4. 脚本会截取浏览器内容区（不含标签栏、地址栏、书签栏），并输出精确的 **1280×800** PNG
5. 依次生成：

   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/capture-store-shot.ps1 -Out store/screenshots/02-learning-card.png
   powershell -ExecutionPolicy Bypass -File scripts/capture-store-shot.ps1 -Out store/screenshots/03-vocabulary.png
   powershell -ExecutionPolicy Bypass -File scripts/capture-store-shot.ps1 -Out store/screenshots/04-settings.png
   powershell -ExecutionPolicy Bypass -File scripts/capture-store-shot.ps1 -Out store/screenshots/05-history.png
   ```

截图窗口建议调整到接近 16:10；脚本会自动缩放并居中，多余区域用白色填充。
