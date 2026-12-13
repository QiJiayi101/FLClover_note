# 笔记同步与发布

日常编辑 `publish-manifest.json` 中 `source` 指向的原笔记。`docs` 是供网站使用的发布副本，由构建自动更新，不必手工复制。

## 首次安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 预览与同步

```powershell
python -m mkdocs serve
```

构建前自动同步当前批准的 52 篇笔记、实际引用的图片和七类课程概览。需要只同步、不启动网站时：

```powershell
python scripts/sync_notes.py
```

预览服务同时监控已批准原笔记所在目录的直接文件。保存原笔记会自动同步并刷新，不递归监控旁边的项目目录。新增附件后应保存引用它的笔记，以触发构建。

同步只读取清单中的笔记，不扫描项目正文。原笔记本身不上传；Git 仓库保存经过图片路径规范化的 `docs` 发布副本。共享附件只在实际引用时复制，文件按内容去重。

## 发布

```powershell
python -m mkdocs build
git diff -- docs mkdocs.yml requirements.txt scripts hooks publish-manifest.json
git add -- docs mkdocs.yml requirements.txt scripts hooks publish-manifest.json .gitignore
git commit -m "Update course notes"
git push origin master
python -m mkdocs gh-deploy
```

`master` 保存笔记和配置，`gh-pages` 保存生成的网站。同步脚本本身不会执行提交或推送。

## 新增或取消发布

编辑 `publish-manifest.json` 的清单，并更新 `mkdocs.yml` 中的导航。新增文件应明确指定原文、目标文件和课程；取消发布时，还应删除 `docs` 中对应的旧发布副本。不要把项目目录加入清单。

原笔记文件名可以包含空格；清单中的 `target` 发布路径使用下划线代替空格，例如 `OS/Chapter_5.md`。导航也使用这个发布路径。

从 GitHub 克隆仓库后没有本地原文时，构建直接使用已经提交的 `docs`。如果只有部分原文存在，或者图片缺失、同名图片无法唯一定位，同步会停止并报告问题；不会写入半成品。

页面“最后更新”来自该发布文件的 Git 提交历史，不代表课程资料本身的编写日期。提交前本地预览看到的是上次提交的日期，正式部署在提交后进行。

正文使用霞鹜文楷屏幕阅读版，字体通过 CDN 按需加载；代码使用等宽字体。字体未加载时使用本机回退字体。
