# Website skills

Free skills that help any AI tool design, build and check websites that look deliberately made, work for everyone and are safe to launch. Made by Astrolay.

| Skill | For |
| --- | --- |
| `website-design` | Look and copy: the common signs of an AI-made site, how strong each one is, when it is fine, and what to do instead |
| `website-build` | Code: accessibility, forms, states, speed, SEO, security headers, modern CSS, app screens |
| `website-launch-check` | Review before going live: 822 known problems, with a report format |
| `website-ai-features` | Chatbots, assistants and other AI features people can trust |

Your own brand and design system always come first. Signs of AI are flags, not bans.

## Install

**Claude** (web, desktop, Cowork, Claude Code): on the Plugins page choose **Add**, **Add marketplace**, enter `astrolay/skills`, turn on **Sync automatically**, then add **astrolay**. Updates then arrive by themselves. If you uploaded these skills as zips before, remove those first. In Claude Code you can also type:

```
/plugin install astrolay --marketplace astrolay/skills
```

**Codex, Cursor, GitHub Copilot, Gemini CLI:**

```bash
git clone https://github.com/astrolay/skills.git ~/astrolay-skills
```

```bash
sh ~/astrolay-skills/tools/install.sh
```

If Claude on the same computer has the plugin, add `--no-claude` to this command and to the update one, so Claude doesn't get every skill twice.

If you already have a skill of your own with the same name, the installer stops, changes nothing and says which folder it is.

To update later, which also says what changed:

```bash
sh ~/astrolay-skills/tools/update.sh
```

**ChatGPT, Gemini or any other chat:** attach `website-skills.md` from the [newest release](https://github.com/astrolay/skills/releases/latest). It holds the main rules of all four in one file.

**One website's folder:** unpack `site-pack.zip` from the [newest release](https://github.com/astrolay/skills/releases/latest) into it. Any AI that opens the folder then follows the skills. If the site already has an `AGENTS.md` or `CLAUDE.md`, join them instead of replacing.

**Any other AI tool:** give it this folder. `AGENTS.md` tells it what to read.

## Good to know

- Counts such as "(~12)" are rough: how many separate sources reported a problem. They are leads, not proof.
- The legal parts describe common practice. They are not legal advice.
- Laws, browser support and search rules change. Files with a year in their name say when they were checked.

## Something wrong?

Open an issue with a source. Fixes are made in our own copy first and then published here, so pull requests are read but not merged directly.

## Licence

MIT, see `LICENSE`. Credits and other licences are in `NOTICE.md`.
