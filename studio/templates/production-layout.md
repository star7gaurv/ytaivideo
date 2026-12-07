# New production checklist
Create productions/<slug>/ with: brief.md, rules/{user-rulings.md,prompt-rules.md,workflow.md}, story/, shots/, entities/ (+ids.json), characters/, locations/, props.md, prompts/, specs/, scenes/, continuity-log.md, credits.md.
Get brief and style approved before generating anything. Then: script -> entities and sheets -> shot plan -> drafts.
Tools take --prod <slug>: python3 -I tools/compile_prompts.py --prod <slug> --check
