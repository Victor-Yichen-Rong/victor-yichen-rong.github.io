# 医学之外 · Beyond Medicine

[中文首页](https://victor-yichen-rong.github.io/) · [English](https://victor-yichen-rong.github.io/en/) · [发布记录](https://github.com/Victor-Yichen-Rong/victor-yichen-rong.github.io/actions)

## 日常写作

1. 每篇文章都发布中英文两版。只需提供一份原稿，由发布者翻译完整正文、标题、摘要和标签，保持原意、引用和署名。两版使用同一日期和栏目。
2. 确认文章可公开。打开 [文章文件夹](content/posts)，选择 **Add file → Upload files**，同时上传两份 Markdown 文件。
3. 选择 **Commit changes**，提交到 main。查看 **Actions → Publish Beyond Medicine**，部署完成后刷新网站。修改文章时，打开原文件，点铅笔，改完再次提交。

公开仓库中的文件和提交历史人人可见。草稿、未脱敏案例和私人笔记请留在本地。即使设置了 draft，提交到仓库的源文件仍然公开。只有准备发布时才上传。不要上传个人证件、患者信息、未公开研究或凭据。

### 文件示例

两份文件使用相同短名，如 `first-note.zh.md` 与 `first-note.en.md`。以下为空白模板，替换标题、日期及正文后再将 draft 改为 false。日期使用上海时间。未来日期的文章需要在到期后手动再运行工作流。

```markdown
---
title: "文章标题"
date: 2026-12-25
draft: true
categories: ["medical-education"]
tags: ["标签一", "标签二"]
---

正文。引用资料时可以使用脚注。[^1]

## 参考文献

1. 作者. 文题. 期刊, 年份. [DOI](https://doi.org/)

[^1]: 补充说明或文献出处。
```

| 栏目 | categories 取值 |
|---|---|
| 医学教育与医生培养 | medical-education |
| 医院与医生之外的选择 | career-development |
| 医学生的准备与行动 | medical-students |
| 医学与产业 | medicine-and-business |
| BD案例解读 | bd-case-studies |
| 个人投资思考 | personal-investing |
| 个人杂记 | reflections |

- 两版同时提交，Hugo 会自动配对。若缺任一语言、语言切换未指向对应文章或发布日期不一致，部署检查会拦截此次更新。发布后，核对中英文首页、栏目及文章页之间的语言切换。搜索同时覆盖两种语言，首页、归档与 RSS 按语言显示。
- 已发布文章保留文件名。若需改网址，在新文件的头部添加 `aliases: ["/posts/旧短名/"]`。英文旧址加 /en/。首页短介绍在 content/_index.zh.md 与 content/_index.en.md，联系信息在 hugo.toml。独立的求学与转行经历在 content/about.zh.md 与 content/about.en.md。
- 图片可放在 static/images/ 下，用 `![说明](/images/文件名.webp)` 引用。上传前去掉敏感信息和不必要的元数据。

## 本地预览与维护

使用 [Hugo 0.173.1](https://github.com/gohugoio/hugo/releases/tag/v0.173.1)，标准版即可。在仓库根目录执行以下命令。

```sh
hugo server -D
# 浏览 http://localhost:1313/ ，结束预览按 Ctrl+C
hugo --cleanDestinationDir --minify --panicOnWarning
python3 scripts/check.py public
```

- GitHub Pages 发布来源选 GitHub Actions。工作流只发布 public/。如构建失败，先看 Actions 中报错的文件与行号，修正后提交。也可还原有问题的提交，再重新部署。不要提交 public/。
- 文章在 content/posts/，栏目在 content/categories/，双语文字在 i18n/，排版在 assets/css/extended/，页面定制在 layouts/。修改模板时在站点层覆盖，保留上游主题的升级路径。
- 使用 [PaperMod](https://github.com/adityatelange/hugo-PaperMod/tree/2ede2cdb9cdbfffdf2419a40d238bc80dd87c227) 本地副本，保留 MIT 许可，略去上游仓库管理文件和示例截图。插图为本项目生成。Hugo 的版本和下载校验值固定在工作流中。建议每年在单独分支检查 Hugo、主题及 Actions 更新，测试后再合并。
- 每季度将完整仓库和文章另存一份离线备份。可用 git bundle create ../beyond-medicine.bundle --all 保存全部提交，另存本地草稿。换平台时将构建生成的 public/ 发布到新主机即可。
- 换域名时先在 GitHub Pages 配置域名、DNS 与 HTTPS，更新 hugo.toml 的 baseURL 并重新部署，检查站点地图、RSS 与旧链接。若将来启用评论，先决定隐私和审核规则，再覆盖 layouts/_partials/comments.html 并开启 comments。当前无外部评论、统计或网上字体。
