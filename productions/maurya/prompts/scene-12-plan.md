# Scene 12 plan (S148-S157), 2026-12-09
Montage of administration: 10 shots. No new sheets needed. Only S148 cites a real reference (PATALIPUTRA CITY sheet 71229684); the rest are inserts, interiors and provincial scenes with no recurring characters or city views, so prompts carry the palette (Mauryan plain cream and earth-brown, timber and earth only, no stone masonry, no statues).
S153 Sudarshana lake: earthen embankment (no stone masonry). S154 Junagadh rock: abstract script, not readable. S157 Shamasastry 1905: Mysore manuscript room, one scholar, early-20th-century dress.
Estimate 71 credits (cap 79), awaiting owner approval. Prompts set on shot panels, nothing generated yet.

## Run 2026-12-09 (owner: "approve"), 71 credits, total 1407. All 10 succeeded, viewed at 768 px
S148 0489c77e-d91f-4fa6-ba48-3cebabe157dc-0 aerial of timber city with palisade, towers, gate and bridge, river with square-sail boats: good; embankment foot reads slightly like masonry; two-river meeting not clear.
S149 f55eb3b2-11ed-4926-94d1-9767f1cf5d4d-0 hands dividing cloth map: good.
S150 c27bd4d9-4297-4f6a-890b-88e29429e46c-0 four officials with palm-leaf bundles in timber hall: good.
S151 b78fd0ac-df0a-40cd-b769-9e9a0a91c5c9-0 farmers with grain at timber granary: good.
S152 e819250b-773a-4d24-9b6c-0cb403f0179e-0 bullock carts on tree-lined road: good.
S153 920ae868-2397-47c8-abeb-a044ee903937-0 workers raising earth embankment at lake: good.
S154 60c84b18-9e94-46a7-8aa2-8ff425388e48-0 carved rock: DEFECT, the script looks like Devanagari, not early Brahmi. Redo candidate (7 credits): "early Brahmi, simple angular characters".
S155 6a750f1f-0203-47d0-beb2-95a418b11bbb-0 informant whispering: good.
S156 59ada964-010a-41bf-9111-94b629e350d8-0 hand turning palm-leaf: good; faint script looks Devanagari-like but tiny.
S157 0c90657c-d46a-47c8-9e14-1410d7981205-0 scholar with palm-leaf bundle: good.

## Approved 2026-12-09 (owner: "approve")
S154 redone a8f4a163-f913-4e13-adaa-5d499a1f4249-0 (7 credits, total 1414): angular early-Brahmi-style script, no Devanagari headline bars; a few glyphs resemble Latin letters, accepted. Scene 12 approved; specs/scene-12.json and scenes/scene-12.md built, lint clean.

## 2026-12-13 - Fix batch (owner: "Yes, both")
- Black bars cropped off S150 and S151 (ffmpeg/ImageMagick, 0 credits): new panels imp-de50949496249e04-p1 and imp-4f81c33d6cb30975-p1 (replace c27bd4d9 and b78fd0ac).
- S154 (app S162) Brahmi draft 69b23cb7-5342-4e03-a70d-0e7647da1a2b-0 (7 credits, gpt-image-2.5-sunburst 1K): current panel a8f4a163 as base plus a Noto Sans Brahmi rendering (imp-9ab574e425e3495f-p1) of "siddham idam tadakam / sudarsanam girinagarad api / mrttikopalavistarayamocchraya". Letters follow the reference; two anusvara dots are missing on line 1; the letter forms are older than about 150 CE. NOT applied; awaiting approval.
- Approved and applied 2026-12-13 (owner: "Apply the draft"): S154 panel = 69b23cb7-5342-4e03-a70d-0e7647da1a2b-0 (replaces a8f4a163). Panel prompt rewritten to use it as the base reference.
