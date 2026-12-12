# 我用的AI工具

| 我用在哪 | 工具 |
| --- | --- |
| IDE | VS Code、IDEA、~~Cursor~~、~~Qoder~~ |
| Agent | Codex、DeepSeek Harness、~~Cursor~~、~~Qoder~~ |
| 模型 | GPT、DeepSeek |
| 聊天 | ChatGPT、DeepSeek、豆包、~~元宝~~、~~Gemini~~ |

Codex 里我用的配置（以前 Cursor、Qoder 也用过）有 [superpowers](https://github.com/obra/superpowers)、~~[andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)~~、[grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md)、[ponytail](https://github.com/DietrichGebert/ponytail)、[huashu-design](https://github.com/alchaincyf/huashu-design)、[ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)。

```bash
npm i -g ui-ux-pro-max-cli@latest && uipro init --ai codex --global
```

- `--global` 装到用户目录。重装前先看 `~/.agents/skills/`，确定要覆盖才加 `--force`。
- 我只留需要的 skill。安装前后各跑一次 `ls -ld ~/.agents/skills/{design,design-system,ui-styling,slides,banner-design,brand}`，看看多了哪些。自己改过的先备份，确认不用了再单独删。
- 同步到 WorkBuddy 用我的[sync-to-workbuddy.sh](https://gist.githubusercontent.com/realgeoffrey/9bcced2d76f72cf2b1466187c15bed63/raw/sync-to-workbuddy.sh)。下载后先看要同步哪些目录，确认后在下载目录执行 `bash sync-to-workbuddy.sh`。
