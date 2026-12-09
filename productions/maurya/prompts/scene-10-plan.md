# Scene 10 plan (S127-S135), prepared 2026-12-09, not generated
Method change: prompts are set directly on each shot's panel generator, with real sheet references (PATALIPUTRA CITY sheet e6e26000-a0c1-4ad1-856e-56996f1940d0-0 for city, YOUNG CHANDRAGUPTA 25901db4 for the king in royal dress, CHANAKYA 7356911f, NANDA COURT 4c335a8d), so a whole scene runs in one call. Panel generator costs about 7-8 credits per shot (estimate 69 for the nine); the draft node is cheaper (about 3-7) but one shot at a time.
Prompts set (not yet run): S127 throne, S128 Chanakya moved, S129 conches and drums, S130 crane crowd at gate, S131 children on shoulders, S132 women light lamps, S133 old farmer, S134 balcony, S135 look west.

## Run 2026-12-09 (owner: "Generate Scene 10"), 69 credits charged
Finished and viewed: S131 bd848664-d4ed-47c5-a363-929e6e2d7b82-0 (children on shoulders, good), S133 81a6c7bc-6028-460b-a4a4-3dc643a361af-0 (old farmer, good), S134 8b1bdb1b-9bcc-480e-8960-b7afcbfb020b-0 (Chandragupta on balcony, crowd below, good), S135 d60ad583-9400-4c18-928d-ceab0981fc28-0 (looks west, face on sheet, good).
Still running after about 6 minutes (job ids): S127 95ee9c62-f0b2-4f4d-954b-df581ce69c93, S128 adc9f2a8-240c-41aa-acfa-c803d2472cc2, S129 1585fa26-5270-430c-81dc-577f340cd375, S130 a42fc4ad-c853-46a5-8ec1-173b8b7e8e0a, S132 27f3d620-9ae6-4f8b-b385-a5122208ffd1. Check with get_jobs; the four finished ones are not yet verified as set on the shot panels.

## Check 2026-12-09 (owner: "Check them now")
Panels confirmed set on shots (get_scene hasStoryboardImage true): S129 1585fa26-5270-430c-81dc-577f340cd375-0 (conches and drums; gate and towers match the masters), S130 a42fc4ad-c853-46a5-8ec1-173b8b7e8e0a-0 (crane crowd over the bridge and open gate; same towers, moat, bridge), S131, S133, S134, S135.
Still running with no image: S127 (95ee9c62-f0b2-4f4d-954b-df581ce69c93), S128 (adc9f2a8-240c-41aa-acfa-c803d2472cc2), S132 (27f3d620-9ae6-4f8b-b385-a5122208ffd1). Both S127 and S128 cite the Nanda court sheet. These jobs have been running more than 10 minutes.

## Scene 10 complete run 2026-12-09 (all nine generated and set as panels; 69 credits, total 1220)
S127 95ee9c62-f0b2-4f4d-954b-df581ce69c93-0: hall with Chandragupta on throne, two rows of ministers. The small gold lions beside the throne are CORRECT: entities/places.md describes the Nanda court with 'golden lions beside' the throne. The no-statues rule (rules/prompt-rules.md line 27) is about idols and religious images, not throne ornaments. No redo needed (corrected 2026-12-09 after owner question).
S128 adc9f2a8-240c-41aa-acfa-c803d2472cc2-0: Chanakya close-up, moist eyes, off-white drape; top-knot not clearly visible. Acceptable, owner to rule.
S132 27f3d620-9ae6-4f8b-b385-a5122208ffd1-0: two women light oil lamps at a carved doorway, marigold garlands. Good.
Note: the jobs took 15-25 minutes for the three slowest; the panel generator is slow when several run at once.
