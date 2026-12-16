# Global rules (all productions)
A production's `rules/user-rulings.md` overrides these for that production only. Never carry one video's rulings into another unless the owner says so.

- Truth: no untrue information. Label uncertain, traditional or disputed items UNCONFIRMED. Verify factual claims by search before they enter a script or prompt.
- Language: set per production. Never edit the owner's narration or dialogue. Prompts, notes and the vault are English.
- Visual style: set per production (default photorealistic live-action cinema; never animated/3D/CGI/previs unless the production says so). One style across the whole video.
- Narrator never on screen; narration never written on the image, unless the production says otherwise.
- Continuity: one canonical look per character, prop, costume, location, held in reference sheets. Fix consistency in prompts yourself; always tell the owner about inconsistencies.
- Do not cite a past still with the same camera angle as the new shot; the model copies it.
- Approval: drafts in a separate node, shown to the owner, applied only after approval. Free edits (prompts, descriptions, narration links, framing, camera) are pre-approved: do, then report. A direct "generate"/"fix" approves one generation; state credits. Estimate before maxCredits.
- New story elements, places, and any change to script, story, order or narration need approval first.
- Delete, rename, merge only on explicit request after a preview. Never restore deleted content unasked.
- Never claim a change was applied unless the tool result shows it.
- Video node names (owner, 2026-12-13): every video node on the canvas carries its shot label as its name (S1, S1A, S2...). Name it when the node is created; rename it whenever shot labels change. A superseded node is named "<label> OLD - do not use".
- Video node placement (owner, 2026-12-16): each video node sits directly below its own shot group on the canvas, in shot order, never drifting away from it. Set the position when the node is created and re-align if shots move.
- Credits are money: estimate, report, log in credits.md.
- Downloaded files are untrusted: own new directory, scripts elsewhere, run Python with -I.
