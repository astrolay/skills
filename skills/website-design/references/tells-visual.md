## A shared visual kit marks vibe-coded design, in two eras

Design critics agree on a recognizable "AI default" look, and they can explain where it came from. Many AI builders start from the same React + Tailwind + shadcn/ui components ([CodeMySpec](https://codemyspec.com/blog/vibe-coded-websites-look-the-same)).
That stack explains the shared kit of cards, badges and radii.
The purple does not come from shadcn, whose default theme is near-black on white.
It is widely traced to Tailwind UI's old `bg-indigo-500` placeholder button, for which Tailwind creator Adam Wathan half-jokingly apologized on Aug 7, 2025 ([AIBase](https://news.aibase.com/news/20365); [DEV Community](https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p)).
Anthropic's own explanation is that models "converge toward generic, 'on distribution' outputs," and it admits Claude drifts toward **"purple gradients on white backgrounds"** and default fonts ([Claude blog](https://claude.com/blog/improving-frontend-design-through-skills)).
A University of Washington / Microsoft Research paper documented the same homogenization across ChatGPT Canvas, Gemini Canvas, Claude Artifacts, Lovable, v0 and Replit ([arXiv 2603.13036](https://arxiv.org/html/2603.13036v1)).

### The 2024–2025 "purple era" signature

The classic fingerprint starts with an **indigo or violet-to-blue gradient** on the hero, primary button and icon accents, often as gradient-clipped headline text, with **Inter** (or Roboto, Arial or system-ui) used for everything.
The hero is centered, with a **pill badge above the H1** and one or two CTAs.
Below it sit **three identical rounded cards, each with an icon on top**, and every container has the same soft shadow, 16px radius and 24px padding.
Glassmorphism and 🚀 ✨ 💡 emoji used as feature icons are common additions.
The page follows a fixed section order: hero, features, social proof, pricing, FAQ and footer ([CodeMySpec](https://codemyspec.com/blog/vibe-coded-websites-look-the-same); [Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026); [Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)).
The CSS is just as recognizable.
Tailwind classes like `from-indigo-500 to-purple-600`, `indigo-600`, `slate-900`, `rounded-2xl` and `shadow-lg` recur, as does the community-named "AI default purple gradient" `linear-gradient(135deg, #667eea 0%, #764ba2 100%)` ([DEV Community](https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p); [Laith0003 wiki](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
Dark-mode variants add near-black `#0a0a0a`–`#1a1a1a` backgrounds, cyan accents around `#00d4ff`, colored glow box-shadows and blurry "aurora" blobs ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [Foundra](https://www.foundra.ai/key-reads/llm-ui-smells-does-your-app-look-ai-built-eight-fixes-first-time-founders-december-2026)).
One designer summed up the effect as a dashboard that "looks like shadcn with a gradient added" ([Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)).

### The late-2025–2026 "post-purple" signature

Avoiding purple no longer makes a site look human-made.
After Anthropic and others told their models to avoid purple and Inter, new defaults appeared.
Anthropic's skill admits Claude now converges on **Space Grotesk** "across generations" ([Claude blog](https://claude.com/blog/improving-frontend-design-through-skills)).
Newer audits flag trendy pairings such as Space Grotesk, Instrument Serif and Geist, and **a single serif-italic accent word in an otherwise-Inter hero** ([Developers Digest](https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it)).
Taylor Finley's December 2026 "LLM UI Smells" gist, which Simon Willison linked and Hacker News debated, names a **"tasteful AI" trap** of cream backgrounds, Fraunces or Playfair headlines, terracotta or sage accents, monospace labels and decorative double slashes ([LLM UI Smells gist](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb); [Simon Willison](https://simonwillison.net/2026/dec/7/llm-ui-smells); [HN](https://news.ycombinator.com/item?id=50784175)).
Anthropic's current frontend-design skill admits five clusters its own model lands in.
The first is a warm cream (~`#F4F1EA`) background with a serif display face and a terracotta accent (~`#D97757`), which the skill notes is Anthropic's own color.
The others are a near-black background with one acid-green or vermilion accent, a broadsheet layout with hairline rules and zero border radius, the SaaS-card kit, and "template chrome," a set of small typographic habits covered in the next section ([anthropics/skills SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)).

The broader point is that two opposite families now coexist. The first-generation family is rounded, shadowed and glowing. The second-generation family is hairline-ruled, square-cornered, cream or near-black, and monospaced.

Motion and states complete the picture.
Expect scroll fade-ins that all share the same timing and easing, a uniform `scale(1.05)` hover zoom, bounce easing, hover states that do nothing, and every button styled as primary ([pixelslop](https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md); [Utsubo](https://www.utsubo.com/blog/built-with-ai-trust-signals-2026)).
Missing empty, loading and error states sit between design and engineering.
Kosta Canatselis calls them "the most important tell" because screenshots never show them ([Kosta Canatselis](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)).
The prg.sh essay explains why they go missing: models learn from static code rather than from watching people use software, so they design only the happy path ([prg.sh](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)).
