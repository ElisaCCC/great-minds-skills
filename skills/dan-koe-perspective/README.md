# Dan Koe · Great Minds Skills

[简体中文](README.md)　·　[English](README_EN.md)

适合定位读者、验证服务需求和规划项目学习。例如，“请用 Dan Koe 视角，把我这份设计案例改成一个能试卖的服务介绍，直接给初稿。”

## 普通对话

复制完整的 [prompt](PROMPT_CN.txt) 到新对话，补上问题即可。可直接说“直接生成”跳过追问。

## 安装到支持技能的工具

[ZIP](https://github.com/ElisaCCC/great-minds-skills/releases/download/v0.1.0/dan-koe-perspective.zip)

解压并保留完整目录。以下为安装路径示例。

- Codex　`~/.codex/skills/dan-koe-perspective/`
- Claude Code　`~/.claude/skills/dan-koe-perspective/`

已有同名独立版时请勿覆盖，建议使用单独项目或提示词。WorkBuddy、Antigravity、Gemini 等工具若无法导入目录，可用提示词。重新加载后明确指定“用 Dan Koe 视角”。

## 证据与边界

[Skill](SKILL.md) · [Research](references/research/01-writings.md) · [Cases](references/cases.md) · [Checks](references/validation.md)

源自独立版归档 [a5b306e](https://github.com/ElisaCCC/dan-koe-perspective/tree/a5b306e9883d0f484eed4f879e8887d04d7a00c3) 。资料为选读，索引用于定位，未覆盖全部原文。在本目录可选用离线检索。

`python3 scripts/search.py "niche" --limit 3`

[Nuwa](https://github.com/alchaincyf/nuwa-skill) · [Template license](NUWA-LICENSE)
