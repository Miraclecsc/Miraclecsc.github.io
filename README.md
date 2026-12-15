# Shuochen Chang's Academic Homepage

已生成完整静态网页，上传即可使用。无需 Node.js、Ruby、Jekyll 或第三方主题。

## 上传到 GitHub Pages

1. 在 GitHub 创建公开仓库 `miraclecsc.github.io`（如果用户名不是 `Miraclecsc`，仓库名使用 `你的用户名.github.io`）。
2. 将本目录内的文件和文件夹上传至仓库根目录。根目录应直接包含 `index.html` 和 `assets/`，不要再套一层文件夹。
3. 打开仓库 **Settings → Pages**，将 **Source** 设置为 **Deploy from a branch**，选择 **master / (root)**，保存。
4. 等待 GitHub Pages 部署完成后，访问 `https://miraclecsc.github.io/`。

也支持项目仓库页面，例如 `https://用户名.github.io/personal_page/`：站内资源均采用相对路径。
如果覆盖已有仓库，请移除旧的 Jekyll 示例页和 citation-crawler workflow，使用本目录中的完整文件。
`.nojekyll` 是空文件，建议一并上传；网页没有 Jekyll 模板语法，遗漏它也不依赖 Jekyll 插件。

官方说明：https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

## 本地预览

直接打开 `index.html` 即可查看，也可以在本目录执行：

```sh
python3 -m http.server 8000
```

然后访问 `http://localhost:8000`。

## 修改内容

| 文件 | 用途 |
| --- | --- |
| `scripts/page.html` | 简介、学历、经历、荣誉和页面结构 |
| `data/publications.json` | 15 篇论文的完整信息、作者、位次、概括、链接和配图 |
| `data/news.json` | 录用消息和日期来源 |
| `assets/css/style.css` | 字体、布局、颜色和移动端样式 |
| `assets/images/avatar.jpg` | 用户提供的头像原图 |
| `assets/images/papers/` | 论文原图，页面不依赖图片外链 |
| `docs/FACT_CHECK.md` | 录用日期核查依据和范围 |
| `docs/ASSET_SOURCES.md` | 论文配图出处 |

修改模板或 JSON 后运行：

```sh
python3 scripts/build.py
python3 scripts/check.py
```

然后把生成的 `index.html` 和修改过的文件一起上传。没有 Python 也可以直接编辑 `index.html`；但以后运行生成器会覆盖直接编辑的内容。

新增论文：复制一个 JSON 条目，设置唯一 `id`，`status` 使用 `accepted` 或 `preprint`。配图暂缺时，将 `image`、`image_alt`、`image_source` 留为空字符串，会自动显示为文字条目。

## 设计与资料

- 顺序：About Me → Education → News → Publications → Experience → Honors & Awards。
- 论文与作者位次以用户最新简历为准，保留 10 篇录用论文和 5 篇在投论文；没有把开源参考项目写成个人贡献。
- News 使用会议官方录用通知月份，不以 arXiv 发布日期代替录用时间，也不将会议统一通知日说成个人收到邮件的精确日期。
- 配图来自对应论文或作者仓库；没有公开配图的论文使用文字排版，不用其他论文的图片代替。
- 页面无广告、统计脚本、外部字体或运行时第三方依赖。
- 从用户提供的 Academic Homepage 模板整理，保留其 MIT 许可。布局参考 Bingjie Gao 的主页；未复制其个人资料。
- 原模板与致谢：https://github.com/RayeRen/acad-homepage.github.io

论文图像及头像的权利归原作者或提供者所有；代码许可不覆盖这些图片。

## 页面样式（本次更新）

- 保留原有内容顺序与论文图文布局，增大正文和论文标题字号。
- 各栏目增加表情标识，教育使用 SJTU 校徽，不显示 GPA 和导师。
- 左栏只保留学历与联系信息；实习列公司、职位、时间及简要研究方向。
- News 固定 220px 高度，可独立滚动；日期可点击跳转到对应论文，消息以 🎉 开头、感叹号结尾。

字体使用参考模板的 Trebuchet MS / Helvetica 字体栈。News 为 18px，论文标题为 21px，概括为 18px，作者为 17px；手机端适当缩放。CSS 自动附加内容哈希版本号，避免旧样式缓存。教育始终采用校徽与文字左右两列。

## Pages 404 排查（2026-12-15）

当前发布来源是 `master / (root)`。账户为 GitHub Free 时，Pages 源仓库必须公开；私有仓库需要支持私有仓库 Pages 的付费方案。历史构建成功不代表当前仍有发布权限。本次 API 返回：`Page is disabled because the current plan does not support GitHub Pages for private repositories.`

经仓库所有者确认，已将仓库改为 Public，并重新保存 `master / (root)` 发布来源、触发 Pages 构建。在投论文延续既有隐藏设置；数据已按新简历更新。今后若改回 Private，需要相应付费方案才能继续使用 Pages。
