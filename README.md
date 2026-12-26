# Jia-qi Guo · 郭家奇

[English](https://jia-qi-13141516.github.io/) · [中文](https://jia-qi-13141516.github.io/zh.html) · [飞书主页](https://rcn12o21on9d.feishu.cn/wiki/RwNCw7aJ8i55VgkVWjgcCtsRn0b)

## 更新主页

在飞书主页现有栏目内编辑，沿用同类条目的格式。论文放在对应年份下，保留作者标色和 DOI。课题保留编号，分别填写项目周期和结项时间。仅知道项目止月时，可以写“已结项（项目止月 2026.12）”。

[GitHub Actions](https://github.com/Jia-qi-13141516/jia-qi-13141516.github.io/actions/workflows/sync.yml) 在北京时间每个偶数小时的第 17 分钟检查公开页面。需要马上更新时，选择 **Run workflow** 并保留默认选项。勾选 **Check both languages without publishing** 可以只预演。任务运行时间受 GitHub 排队情况影响。

已有译文会保留。只改了中文简介时，工作流在 GitHub 托管的运行器内翻译改动段落。之后在飞书修改对应英文段落即可替换机器译文。首页不会同步期刊分区或影响因子。明确识别的封面和名片首位竖版头像可以同步，其他附件不导入。

若发现栏目缺失、日期冲突、批量删除或无法识别的新格式，先从 Actions 查看记录。正文通过校验后才会提交。没有公开内容变动时同步任务不会产生提交。若提交已成功但 Pages 发布失败，可重新运行工作流。

## 云端巡检与保活

[主页巡检](https://github.com/Jia-qi-13141516/jia-qi-13141516.github.io/actions/workflows/profile-health.yml) 于北京时间每周一 09:43 检查同步任务状态，并逐一比对已发布的中英文主页、头像和封面。首次巡检以及此后主分支连续 30 天没有提交时，机器人会将本次检查结果写入 [巡检记录](.github/profile-health.json)。其他周的结果保存在对应的 Actions 运行摘要中。巡检不改动网页或飞书。

如果 GitHub 因长期无活动而停用同步任务，仍能运行的巡检任务会尝试恢复同步。手动停用的任务保持停用。若两个任务都已停用，可在 Actions 分别进入对应工作流，选择 **Enable workflow**。

## Maintenance

GitHub-hosted Ubuntu runners read the public profile without signing in. The workflow uses the short-lived repository token for publication. No Feishu app credentials or paid translation API are required. New translations run locally on the runner using [HY-MT1.5](https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF) with [llama.cpp](https://github.com/ggml-org/llama.cpp). The source snapshots are temporary. The hashes under `sourceEnglish` track changes to the English biography.

To test the parser and rebuild the static site from the checked-in profile, run these commands with Python 3.9 or newer.

```sh
python3 -B .github/sync/test_sync.py
python3 -B build.py
python3 -B .github/sync/check_site.py
```

The portrait and Yan’an landscape come from the Feishu profile. Fonts are [Newsreader](assets/Newsreader-OFL.txt) and a [Noto Serif SC](assets/NotoSerifSC-OFL.txt) subset supplemented by system fonts.
