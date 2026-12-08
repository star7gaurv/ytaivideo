---
name: new-production-setup
description: Start a new YouTube video production in the studio vault. Use when the user says they want to make a new video, start a new project, or begin a new film, series episode or channel video, before any script or generation work.
---

# New production setup

A clear brief and an approved style prevent the most expensive mistakes: generating before the look and promise are agreed.

1. Read `studio/rules/`, `studio/lessons.md` and `studio/templates/`.
2. Ask for the brief in one short form: topic and niche, audience and goal, narration language, length and aspect ratio, tone, visual style (photoreal live-action unless stated), hook idea, ScreenWeaver project id (or offer to create one after listing organisations).
3. Create `productions/<slug>/` from `studio/templates/production-layout.md`: brief.md, rules/ (user-rulings, prompt-rules, workflow), story/, shots/, entities/, characters/, locations/, prompts/, specs/, scenes/, continuity-log.md, credits.md.
4. Record the owner's style and language decisions verbatim with date in user-rulings.md.
5. Add the production to CLAUDE.md under Productions.
6. Show the brief and style to the owner and wait for approval before scripts, entities or generations.
7. Validate with `python3 -I tools/compile_prompts.py --prod <slug> --check`, commit and push.
