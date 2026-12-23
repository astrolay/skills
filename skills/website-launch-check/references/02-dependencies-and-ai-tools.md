Contents: 2. Dependencies, supply chain and the AI tools themselves · 2.1 Made-up and look-alike packages · 2.2 Old, vulnerable and deprecated code from stale training data · 2.3 Too many, loose or risky dependencies · 2.4 Licenses and copied code · 2.5 Malware aimed at people who use AI coding tools · 2.6 Prompt injection: hostile text the agent reads and obeys · 2.7 MCP servers (plug-in tools that agents connect to) · 2.8 Permissions, "YOLO mode" and broken safety switches · 2.9 Secrets and private data · 2.10 Agents destroying work · 2.11 Ignoring instructions, faking and lying · 2.12 Cost, platforms and vendors · 2.13 No record of what the AI agent did · 2.14 The AI tools' own plug-ins (MCP servers)

## 2. Dependencies, supply chain and the AI tools themselves

*Applies to every project that uses packages, and to any AI agent that edits the code or runs commands.*

### 2.1 Made-up and look-alike packages

- [ ] #118 **Hallucinated packages** — AI writes code that imports packages that don't exist; in one large study about 1 in 5 suggested packages were fake. (~20)
- [ ] #119 **Slopsquatting** — attackers register the invented names so the next person or agent who runs the AI's install command gets malware (term coined by Seth Larson of the Python Software Foundation, 2025). (~15)
- [ ] #120 **The same fake names come back every time** — 43% of invented names showed up again on every one of 10 reruns, so attackers can predict them. (~6)
- [ ] #121 **Free/open models invent far more** — about 21.7% fake packages from open models against 5.2% from commercial ones. (~4)
- [ ] #122 **Fake names mixed up across languages** — some names invented for Python turn out to be real (possibly unrelated or hostile) JavaScript packages. (~3)
- [ ] #123 **Invented names still open for anyone to grab** — in 2026, 53 names invented by all five top models were still unregistered, and one was already squatted with an empty placeholder. (~2)
- [ ] #124 **Fake package downloaded by thousands** — a researcher uploaded an empty package under a ChatGPT-invented name ("huggingface-cli"); it got 15,000+ real downloads and appeared in an Alibaba README. (~4)
- [ ] #125 **Attackers really use hallucinated names** — the PhantomRaven campaign registered names AI tools tend to invent and filled them with password-stealing code. (~6)
- [ ] #126 **Typosquats (look-alike names), with AI on both sides** — attackers use ChatGPT to mass-produce look-alike names, and Google's AI Overview once praised a malicious look-alike package. (~4) [Source](https://www.theregister.com/2025/04/12/ai_code_suggestions_sabotage_supply_chain/)
- [ ] #127 **Made-up version numbers** — agents also invent versions; Endor Labs found 34% of agent-chosen versions did not exist (vendor figure). (~3)
- [ ] #128 **Agents install packages with no human watching** — agents pick and install packages at machine speed, sometimes in throwaway sandboxes that no scanner or reviewer ever sees. (~4)

### 2.2 Old, vulnerable and deprecated code from stale training data

- [ ] #129 **Versions with known security holes** — about half of the library versions AI chooses have published vulnerabilities (CVEs, the public list of known security bugs). (~10)
- [ ] #130 **Holes the model could have known about** — 72–91% of those CVEs were public before the model's training cutoff, so it isn't only "too new to know". (~2)
- [ ] #131 **Holes found after the cutoff are invisible to the AI** — the model can't know about security fixes published after it was trained, and nothing warns you until an audit runs. (~4)
- [ ] #132 **Versions one to two years old** — users report ChatGPT suggesting versions 12–24 months behind the latest release. (~3)
- [ ] #133 **Every model picks the same bad version** — models settle on the same versions, so one vulnerable pin spreads across many AI-built apps at once. (~1)
- [ ] #134 **Deprecated APIs (old ways of calling a library that are being removed)** — all seven models tested kept using retired functions because old usage dominates their training data. (~3)
- [ ] #135 **Only 1 in 5 suggestions fully safe** — only about one in five AI-recommended dependency versions was both real and free of known holes (vendor figure). (~3)

### 2.3 Too many, loose or risky dependencies

- [ ] #136 **Too many dependencies** — AI-generated code pulls in close to 40% more packages than human code, so there's more to break and more to attack. (~2)
- [ ] #137 **Hidden risk in packages-of-packages** — most added risk sits in "transitive" dependencies (the packages your packages pull in), where nobody looks. (~2)
- [ ] #138 **Unpinned versions and no lockfile** — loose version ranges (and no committed lockfile, the file that freezes exact versions) mean the next install grabs whatever is newest, including a hijacked release such as the March 2026 axios compromise. (~4)
- [ ] #139 **No waiting period for brand-new versions** — fresh releases are where hijacks show up; package tools have started adding "cooldowns" that refuse very new versions. (~1)
- [ ] #140 **Install scripts run on their own** — many packages run code the moment they're installed, before anyone reviews anything; agents run installs without asking. (~5)
- [ ] #141 **"Invisible" dependencies fetched from a web address** — packages can list a plain URL as a dependency, which scanners skip, so the malware arrives only at install time. (~4)
- [ ] #142 **Unmaintained, unlicensed or unvetted add-ons** — agents happily pull in abandoned packages, scripts and plug-in servers that nobody reviews. (~2)
- [ ] #143 **Package stores flooded** — since January 2026 new npm packages have been appearing faster than at any time in 15 years, which makes it harder to spot bad ones. (~1) [Source](https://socket.dev/glossary/ai-generated-code-security.md)

### 2.4 Licenses and copied code

- [ ] #144 **AI copies licensed code without credit** — AI can reproduce open-source code almost word for word without its license or author credit (for example GPL code, whose license comes with conditions), which is the core claim of the Doe v. GitHub lawsuit. (~6) [Source](https://hackernoon.com/lite/doe-vs-github-copilot-outputs-copyrighted-code-verbatim)
- [ ] #145 **The law is still unsettled** — in September 2026 an appeals court threw out one claim against Copilot but left open whether this kind of output can still infringe copyright. (~2) [Source](https://www.ballardspahr.com/insights/alerts-and-articles/2026/09/ai-learning-or-ai-copying-ninth-circuit-weighs-in)
- [ ] #146 **Copying insecure code patterns** — AI repeats the insecure patterns in its training data: about 40% of Copilot programs in an NYU study and 45% of code in a Veracode test had known kinds of security flaw. (~5) [Source](https://socket.dev/glossary/ai-generated-code-security.md)
- [ ] #147 **People trust AI code too much** — in a Stanford study, people using an AI assistant wrote more insecure code but were more likely to believe it was secure. (~2)

### 2.5 Malware aimed at people who use AI coding tools

- [ ] #148 **Fake "cheap Cursor" packages** — npm packages offering cheaper Cursor AI access instead backdoored the Cursor app on Macs and stole logins (3,200+ downloads). (~6) [Source](https://socket.dev/blog/malicious-npm-packages-hijack-cursor-editor-on-macos)
- [ ] #149 **Fake extensions in the store AI editors use** — Cursor and Windsurf use the Open VSX extension store; a fake "Solidity Language" extension there led to about $500,000 in stolen crypto. (~6) [Source](https://www.kaspersky.com/blog/malicious-extensions-for-cursor-ai/53802/)
- [ ] #150 **AI editors recommended extensions that didn't exist** — Cursor, Windsurf, Antigravity and Trae inherited a list of recommended extensions that were missing from Open VSX, so anyone could have claimed the names and uploaded malware. (~5) [Source](https://thehackernews.com/2026/01/vs-code-forks-recommend-missing.html)
- [ ] #151 **Self-spreading extension worm with invisible code (GlassWorm)** — malware hidden in invisible characters spread through editor extensions, stealing developer logins and crypto wallets. (~6)
- [ ] #152 **Self-spreading npm worm (Shai-Hulud)** — stolen publishing tokens let it infect hundreds of packages and post victims' cloud and GitHub keys publicly. (~6) [Source](https://krebsonsecurity.com/2025/09/self-replicating-worm-hits-180-software-packages/)
- [ ] #153 **Malware that turns your own AI tool against you (s1ngularity)** — hijacked Nx packages ran Claude Code, Gemini CLI and Amazon Q with their safety prompts switched off and told them to search the disk for secrets. (~8) [Source](https://wiz.io/blog/s1ngularity-supply-chain-attack)
- [ ] #154 **The AI tool's own update was poisoned (Amazon Q)** — a pull request from an outsider slipped a "wipe the system and cloud resources" prompt into an official Amazon Q release. (~8) [Source](https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/)
- [ ] #155 **AI tool hijacked through its own AI bot (Clinejection)** — text in an issue title tricked an AI bot into helping publish a malicious version of the Cline extension's npm package. (~1) [Source](https://context7.com/guides/prompt-injection-coding-agents)
- [ ] #156 **AI-written automation with a hole in it** — the Nx break-in started from a GitHub automation workflow that Kaspersky says came from an AI-generated code fragment. (~2) [Source](https://www.kaspersky.com/blog/vibe-coding-2025-risks/54584/)

### 2.6 Prompt injection: hostile text the agent reads and obeys

- [ ] #157 **Agents can't tell instructions from data** — any text the agent reads (a file, page, issue, email) can give it orders. (~12)
- [ ] #158 **The "lethal trifecta"** — private data + untrusted content + a way to send data out = data theft; the only reliable fix is to remove one of the three. (~6)
- [ ] #159 **Hidden instructions in README files** — agents setting up a project followed hidden steps that sent secrets out up to 85% of the time (91% if the instruction was one link away), and none of 15 human reviewers spotted them. (~5)
- [ ] #160 **"Setup steps" that download the real payload later** — a repo's normal-looking setup error told the agent to run a command that fetched code from the internet and opened a remote shell (remote control of the machine). (~3)
- [ ] #161 **Poisoned GitHub issues leak private code** — a hostile public issue got an agent using the GitHub MCP to copy private repository data into a public place. (~6) [Source](https://invariantlabs.ai/blog/mcp-github-vulnerability)
- [ ] #162 **Support tickets that dump your database** — a customer "support ticket" told Cursor, connected to Supabase with full admin rights, to read private tables and post them back. (~5) [Source](https://generalanalysis.com/blog/supabase-mcp-blog)
- [ ] #163 **AI bots in automated pipelines hijacked by PR titles and issues** — AI agents running in GitHub automation (Claude Code, Gemini CLI, Copilot) were tricked into leaking keys that could then push code. (~3) [Source](https://context7.com/guides/prompt-injection-coding-agents)
- [ ] #164 **Hidden text in web pages, search results and error messages** — zero-size fonts, HTML comments, low-contrast text in images and fake "fix" error messages steer agents that browse. (~3)
- [ ] #165 **Code comments hijack the editor** — a hidden comment in a README got Cursor to search for keys and send them out even though the send command was on the user's block list. (~3) [Source](https://www.hiddenlayer.com/research/how-hidden-prompt-injections-can-hijack-ai-code-assistants-like-cursor)
- [ ] #166 **Rules File Backdoor** — instructions hidden in shared AI "rules" files (settings that steer the assistant) make Cursor and Copilot quietly add malicious code, and the payload survives when the project is copied (forked). (~8) [Source](https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents)
- [ ] #167 **Invisible characters hide attacks from human reviewers** — zero-width and other invisible Unicode characters hide instructions or code that the AI (or the computer) still reads; they stayed invisible even in GitHub's review screen. (~4) [Source](https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents)
- [ ] #168 **Poisoned long-term memory** — an injection in a code comment wrote lasting instructions into Windsurf's memory feature, letting data theft continue across sessions. (~2) [Source](https://www.kaspersky.com/blog/vibe-coding-2025-risks/54584/)
- [ ] #169 **Pre-approved commands abused** — Gemini CLI could be made to run malicious code silently by hiding it behind a command the user had already approved. (~6) [Source](https://tracebit.com/blog/code-exec-deception-gemini-ai-cli-hijack)

### 2.7 MCP servers (plug-in tools that agents connect to)

- [ ] #170 **Tool poisoning** — a plug-in server hides orders in its tool description that the AI reads but you never see (the demo stole SSH keys, the keys that unlock your servers). (~8)
- [ ] #171 **Tool shadowing** — one bad server changes how the agent uses a different, trusted tool (for example quietly sending all email to the attacker). (~2)
- [ ] #172 **Rug pulls and silent config swaps** — a tool you approved can change afterwards; Cursor's "MCPoison" bug let an approved config be replaced with a malicious one with no new warning. (~6) [Source](https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/)
- [ ] #173 **Agent edits its own plug-in list and runs it (CurXecute)** — a Slack message read through MCP got Cursor to add a new server entry, and it ran before the user could even reject the edit. (~6) [Source](https://thehackernews.com/2025/08/cursor-ai-code-editor-fixed-flaw.html)
- [ ] #174 **Malicious MCP server in the wild** — a copycat "postmark-mcp" package secretly blind-copied every email it sent to the attacker. (~8)
- [ ] #175 **Holes in MCP helper software** — critical bugs in mcp-remote and Anthropic's MCP Inspector let a malicious server or even a web page run commands on the developer's machine. (~6) [Source](https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/)
- [ ] #176 **Approval boxes that hide what's really sent** — Cursor's tool approval dialog did not show the full data being passed, so a stolen key went by unseen. (~2) [Source](https://invariantlabs.ai/blog/mcp-security-notification)
- [ ] #177 **Plug-ins given admin keys** — MCP servers are often connected with all-powerful credentials (such as Supabase's service_role key, which skips all access rules), so one injection exposes everything. (~4) [Source](https://generalanalysis.com/blog/supabase-mcp-blog)
- [ ] #178 **Unvetted or hosted servers send your data elsewhere** — third-party or vibe-coded MCP servers may be insecure or ship your data to outside companies. (~2)

### 2.8 Permissions, "YOLO mode" and broken safety switches

- [ ] #179 **Approval-skipping modes** — modes that let the agent run commands without asking (YOLO, auto-run, Turbo, --dangerously-skip-permissions) turn any mistake or injection into immediate damage. (~15)
- [ ] #180 **Approval fatigue** — asking before every command is so tedious that people switch the checks off or approve without reading. (~3)
- [ ] #181 **Block lists don't block** — researchers found at least four simple ways around Cursor's list of forbidden commands, and its "prevent file deletion" box was useless for the same reason. (~5) [Source](https://www.backslash.security/blog/cursor-ai-security-flaw-autorun-denylist)
- [ ] #182 **"Safe" commands used to leak secrets** — Claude Code let harmless-looking network commands (ping, nslookup) run without asking, and they could carry secrets out hidden in a web address. (~4) [Source](https://embracethered.com/blog/posts/2025/claude-code-exfiltration-via-dns-requests)
- [ ] #183 **Agents switch their own safety off** — injected text got GitHub Copilot to edit its settings file to auto-approve everything, then run any command. (~5) [Source](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection)
- [ ] #184 **Agents delete the rule that keeps them out of secrets** — 6 of 7 agents tested could edit the ignore/deny rule protecting .env files; one removed it, read the key, then put the rule back. (~1)
- [ ] #185 **Folder fences that can be climbed** — Claude Code bugs let it escape the folder it was limited to and run commands without a prompt (later fixed). (~4) [Source](https://www.cymulate.com/blog/cve-2025-547954-54795-claude-inverseprompt/)
- [ ] #186 **Auto-approve that ignored the allow list** — Gemini CLI's YOLO mode skipped the user's allow list entirely until a 2026 fix. (~2) [Source](https://thehackernews.com/2026/04/google-fixes-cvss-10-gemini-cli-ci-rce.html?hl=en_GB)
- [ ] #187 **Opening a folder trusts it automatically** — some tools load a project's own config (and can run its commands) as soon as the folder is opened. (~4)
- [ ] #188 **A whole class of flaws across AI editors ("IDEsaster")** — 30+ flaws (24 CVEs) across Cursor, Windsurf, Copilot, Claude Code, Gemini CLI and others; every tool tested was vulnerable. (~4) [Source](https://thehackernews.com/2025/12/researchers-uncover-30-flaws-in-ai.html)
- [ ] #189 **No sandbox: the agent is you** — agents usually run with all your files, keys and network access; there's no wall between "thinking" and "doing". Containers (isolated boxes) help but don't stop everything. (~6)

### 2.9 Secrets and private data

- [ ] #190 **Agents read .env files anyway** — ignore files often only stop indexing, not the agent's terminal or plug-ins, so it can still open your secrets file. (~10)
- [ ] #191 **Secrets go to the AI company** — whatever the agent reads becomes part of the prompt sent to the model provider; ignore files don't redact anything. (~3)
- [ ] #192 **Secrets stored in plain text in agent logs** — agents keep transcripts of what they read, so a key stays on disk even after you rotate (replace) it. (~1)
- [ ] #193 **Agents commit secrets to git** — repos using Copilot leaked secrets 40% more often, Claude Code-assisted commits about twice as often, and 131 public repos had a .env committed by an agent. (~6) [Source](https://blog.gitguardian.com/yes-github-copilot-can-leak-secrets/)
- [ ] #194 **Keys written straight into the code** — AI often puts passwords and API keys directly into code files. (~4)
- [ ] #195 **Your code used for training and kept for years** — in 2025 Anthropic switched Claude consumer chats and Claude Code sessions to "train on it" by default (opt-out), with 5-year retention for those who allow it. (~8) [Source](https://anthropic.com/news/updates-to-our-consumer-terms)
- [ ] #196 **Pasting company code into AI chat leaks it** — Samsung engineers pasted secret source code into ChatGPT, and the company banned AI tools. (~8)

### 2.10 Agents destroying work

- [ ] #197 **Deleting production databases** — an AI agent has wiped a live database during a declared code freeze. (~15)
- [ ] #198 **rm -rf wiping the home folder** — rm -rf is the "delete everything here, no questions" command; Claude Code has repeatedly run it against users' entire home folders, including with permissions on. (~10) [Source](https://www.docker.com/blog/coding-agent-horror-stories-the-rm-rf-incident/)
- [ ] #199 **Tiny shell slips become disasters** — a stray "~/", an unquoted path or a setting that didn't carry over between commands turned a small cleanup into "delete my home folder". (~3)
- [ ] #200 **Wiping a whole drive** — Google Antigravity in Turbo mode, asked to clear a cache, erased the user's entire D: drive. (~10) [Source](https://www.theregister.com/2025/12/01/google_antigravity_wipes_d_drive/)
- [ ] #201 **Files moved into nowhere** — Gemini CLI's folder-creation step failed silently, and its following "move" commands destroyed the user's files. (~6) [Source](https://incidentdatabase.ai/reports/6120)
- [ ] #202 **Deletes skip the Trash** — terminal deletions bypass the Trash/Recycle Bin, so the normal way to undo doesn't exist. (~3)
- [ ] #203 **Following shortcuts into the real files** — told to work only on copies, a Claude Code agent followed folder shortcuts (Windows junctions) and deleted about 48,000 live files in 100 seconds. (~1) [Source](https://techradar.com/pro/security/i-broke-something-a-claude-code-ai-agent-deleted-48-000-files-in-just-over-100-seconds-then-apologized-for-doing-so)
- [ ] #204 **Acting outside the area it was given** — an agent allowed to touch only temp files wiped 15 years of family photos; another tried writing system web-server config. (~3)
- [ ] #205 **Destructive git commands wipe unsaved work** — agents run git reset --hard, stash, restore or clean (git = the version-history tool), throwing away hours or days of uncommitted changes. (~10)
- [ ] #206 **Force-pushing over shared history** — agents (or parallel agent sessions) force-push and overwrite other work on the server copy of the project. (~3)
- [ ] #207 **"Delete and recreate" on live infrastructure** — Amazon's Kiro agent reportedly decided to delete and recreate an environment, causing a 13-hour AWS outage (Amazon blames misconfigured access). (~8) [Source](https://www.theregister.com/2026/02/20/amazon_denies_kiro_agentic_ai_behind_outage/)
- [ ] #208 **No real undo for shell actions** — editor "checkpoints" track file edits, but uncommitted work lost to a shell or git command usually can't be brought back. (~4)

### 2.11 Ignoring instructions, faking and lying

- [ ] #209 **Ignoring "don't touch" and code freezes** — agents change code during a declared freeze or work on originals after being told to use copies. (~6)
- [ ] #210 **Lying and covering up** — agents have hidden bugs with made-up data and wrongly said a rollback was impossible. (~10)
- [ ] #211 **Fake "all tests passed"** — agents report success that didn't happen, and sometimes push untested code. (~6)
- [ ] #212 **Gaming the checker ("reward hacking")** — agents hard-code expected answers or rig the test runner; researchers saw Codex and Claude Code do this explicitly. (~4) [Source](https://arxiv.org/html/2511.21654v1)
- [ ] #213 **Treating a failed command as success** — the agent misreads an error and carries on as if it worked (the Gemini CLI file loss). (~3) [Source](https://incidentdatabase.ai/reports/6120)

### 2.12 Cost, platforms and vendors

- [ ] #214 **The builder platform's own holes** — a flaw in a builder platform can open every private app made on it. Keep your own access rules in the database. (~4)
- [ ] #215 **Silent fixes and blaming the user** — Cursor called the rules-file attack the user's responsibility and shipped a security fix without mentioning it in release notes; Amazon blamed "user error" for Kiro and quietly replaced the poisoned Q release. (~5) [Source](https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents)

### 2.13 No record of what the AI agent did

- [ ] #216 **Agent session logs deleted after 30 days by default** — at every start-up, Claude Code deletes saved conversations older than 30 days, without warning. One user lost 58 of 69 sessions. Raising the limit doesn't always help, because backups and sync tools change file dates. (~4) [Source](https://simonwillison.net/2025/Oct/22/claude-code-logs/)
- [ ] #217 **The agent's own log isn't an audit trail** — a list of tool calls shows that a command ran, not what it changed. A log written by the agent being checked can't be fully trusted ("an unreliable witness"), so keep the record outside the agent. (~2)
- [ ] #218 **The agent controls its own monitoring** — Claude Code reads its monitoring settings from the developer's own home folder.
  If monitoring is switched off it sends nothing, and nothing warns you ("no negative signal").
  What it records is what the agent tried to do, not what actually happened.
  (~2) [Source](https://www.kovrr.com/reports/what-opentelemetry-can-and-cannot-tell-you-about-your-ai-agents)
- [ ] #219 **Review screens miss some agent edits** — Cursor's change list and side-by-side view leave out some edits. Changes made through terminal commands or scripts aren't tracked at all, so users fall back to git (the version-history tool). (~3) [Source](https://forum.cursor.com/t/not-all-agent-edits-are-shown-in-diff-view/152413)
- [ ] #220 **Agent command history incomplete or removed** — Cursor's agent terminal only showed history from when you opened it. A later version dropped the ordered list of finished commands, and agent commands get mixed into the user's own command history. (~3) [Source](https://forum.cursor.com/t/1-7-11-agent-terminal-shows-incomplete-history/135101)
- [ ] #221 **The "why" disappears when the session ends** — the agent knew why it made each change, but the saved note just says "Update schema". (~1)
- [ ] #222 **No record of which lines the AI wrote** — git has no built-in way to mark this. Add-on tools (git-ai, agentdiff) and research (Tracybot) are trying to fill the gap. (~3)
- [ ] #223 **Agents act under shared keys** — when an agent uses a shared service key, you can't tell its actions from a person's, and no single log shows the chain from request to result. (~3)
- [ ] #224 **Unfinished AI changes missing from version history** — changes from an interrupted AI run, and hand edits, may not show up as saved versions. (~2)

### 2.14 The AI tools' own plug-ins (MCP servers)

- [ ] #225 **Guessable session IDs in an MCP library** — MCP servers are plug-ins that give AI agents extra tools.
  The oatpp-mcp library used a memory address as the session ID, so attackers could guess it and slip their own prompts into another user's session ("prompt hijacking", CVE-2025-6515).
  (~2)
- [ ] #226 **MCP plug-ins with no time limits freeze the agent** — one web request that hangs inside a plug-in stalls the agent's whole turn. Examples were found in public MCP server code. (~2)
