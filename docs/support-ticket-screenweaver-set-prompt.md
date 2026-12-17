Subject: MCP set_prompt / set_node_settings fail with "reading and checking the project took 47-49 s" (nothing written)

Project: Maurya: Rise and Fall (ID ZV8ltFyMoY1z1myWrYu4)
Date: 2026-12-17

Problem
Through the ScreenWeaver MCP connector, set_prompt (and earlier set_node_settings) fail every time with:

  code: unavailable
  message: "Nothing was written: reading and checking the project took 47 s, too close to the call's time limit to write safely. Call again with the same input."
  details: { written: false }

Observed today
- 5 consecutive set_prompt calls failed: 9 prompts, 3 prompts, then 1 prompt (three times). Reported check time 47, 48, 48, 49, 49 s.
- Batch size makes no difference, so the delay is the project-wide read and check, not the payload.
- Target: Scene 8 Production group (scene f939d235-d326-40d5-af43-ba6fb7243c68), video nodes S98-S106 (empty prompts). Example node: aiVideoGen-c303cf9a-bc36-4df3-81ec-974c552f5a4a.
- Read calls (get_group, list_shots, get_project_outline) work normally.
- The same error occurred repeatedly on 2026-12-16 (Scenes 6 and 7) and only cleared after many retries. Scene 6 prompts were never written.

Project size
18 scenes, 232 shots, 28 characters, 40 places, 6 objects. Many video nodes per scene.

Impact
Blocks prompt, reference and setting updates for video nodes. Nothing is generated and no credits are involved.

Request
1. Please confirm the cause and whether the project check can be made faster, or the time limit raised, for large projects.
2. Please confirm no partial writes occur when this error is returned.
3. Suggest a supported workaround for bulk prompt updates.
