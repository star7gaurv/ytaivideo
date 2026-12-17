# Reference-sheet prompts (story-element storyboard groups)

Exported verbatim from ScreenWeaver `get_group` (story_element, group `storyboard`). `{DESC}` = `@#mb-<entityId>-description`; `{NAME}` = entity name; `{REF}` = `@#aiImageGen-<id>`.
Coverage: 11 of about 35 sheets fetched so far (those below). The rest follow template A, B or C and still need fetching to confirm the exact text.

## Template A - default character sheet (nano-banana-2, 16:9, 1K)
Used by: CHANAKYA, BOY CHANDRAGUPTA, HEADMAN'S SON, POTTER'S SON. Adult wording: "consistent human body proportions"; child wording: "consistent child body proportions". WARNING: this template is the default and is not wholly photoreal-safe; it does say "not 3D animation, not CGI" but older sheets may carry "3D Animated Film Previs" wording (sweep pending).

```
Reference sheet of {NAME}, based on this description: {DESC} .

Use the referenced description as the single source of truth for the character design. Resolve any unspecified visual details once, then keep them strictly identical across every view. Do not redesign, simplify, add, remove, or change clothing, hairstyle, body proportions, colors, accessories, equipment, markings, or distinctive features between views.

Create a clean full-body live-action photographic character reference sheet on a single image.

Show four full-body views arranged side-by-side, evenly spaced, all at exactly the same scale and standing on the same ground line:

(1) front view
(2) three-quarter front view
(3) strict side profile
(4) back view

All four body views must show the complete character from head to toe with no cropping, no overlap, and consistent human body proportions. Use an orthographic or near-orthographic studio photography presentation shot on a telephoto lens (85mm-135mm) with minimal perspective distortion.

Also include one separate enlarged close-up portrait inset of the face/head at a neutral three-quarter angle with a neutral expression. The head inset may be larger than the full-body views but must not overlap or obscure them.

Neutral standing pose, balanced posture, arms relaxed naturally at the sides unless the character's anatomy or design requires otherwise.

Same exact real human actor/subject in every view. Maintain identical facial structure, skin blemishes, hairstyle, silhouette, clothing construction, woven fabrics, accessories, equipment, colors, proportions, and distinctive features.

Cinema-realistic live-action studio photography, raw film still look, lifelike human skin texture with visible pores, fine wrinkles, and natural imperfections, authentic individual hair strands, realistic hand-woven natural fabric textures with natural drape and creases, true-to-life materials, neutral softbox studio lighting, soft controlled shadows, natural color grading, plain seamless white studio cyclorama background.

Authentic live-action film production wardrobe and casting test photography, photorealistic, not 3D animation, not CGI, not stylized, not painterly, not concept-art variations.

No logos, no text, no labels, no captions, no watermarks, no signatures, no arrows, no annotations, no measurements, no frame, no border.
```
Child variant (BOY CHANDRAGUPTA, HEADMAN'S SON, POTTER'S SON) differences: "consistent child body proportions"; "Neutral standing pose, balanced posture, arms relaxed naturally at the sides."; "Same exact real child actor in every view, in modest period clothing."; skin line "natural age-appropriate skin" (HEADMAN'S SON adds "boy look"); no accessories/equipment/blemish list.

## CHANAKYA LOOSE HAIR (nano-banana-2) - edit of the approved sheet
```
Reference sheet of CHANAKYA LOOSE HAIR, based on this description: {DESC} .

The attached image is the approved sheet of the same man with his tuft tied: @#aiImageGen-ef8c27a7-c75c-480f-a6d0-c300a46f7284 . Keep the same real actor, face, shaved head, body, clothing, sandals, staff, layout and white studio background. Change only the tuft: untie the knot so one long loose lock of black hair from the back of the crown falls over one shoulder, clearly visible in every view. Do not give him a full head of hair.

Four full-body views side by side at the same scale: front, three-quarter, side profile, back, plus one head close-up inset. Cinema-realistic live-action studio photography. No text, labels, watermarks or borders.
```
(The referenced aiImageGen node outputs the CHANAKYA sheet, mediaId b8861b81-bc50-4716-a9a6-21b66da0ba3a-0.)

## Template B - photoreal character sheet (gpt-image-2.5-sunburst, quality medium) - GUARDIAN
```
Photorealistic live-action costume and casting reference sheet of GUARDIAN, a real human actor photographed on a plain white studio background, based on this description: {DESC}.

Use the description as the single source of truth. Keep face, hair, beard, clothing and proportions strictly identical across every view.

One image with four full-body views side by side, same scale, same ground line, head to toe, no cropping or overlap: (1) front, (2) three-quarter front, (3) strict side profile, (4) back. Plus one separate enlarged close-up of the face at a neutral three-quarter angle, neutral expression, not overlapping the full-body views. Neutral standing pose, arms relaxed.

Look: real photograph of a real person, natural skin with pores, fine lines, uneven tone and stubble texture, natural hair and beard strands, real woven undyed cotton with visible weave, creases and wear, worn leather sandals, work-worn hands. Soft even studio light, 85mm lens, subtle film grain. Not 3D, CGI, previs, render, doll-like, airbrushed, smooth or illustration.

No logos, text, labels, captions, watermark, arrows, annotations, frame or border.
```

## Template C - place sheet (nano-banana-2) - VILLAGE GROUND BESIDE A TREE
```
Photorealistic live-action reference image of {NAME}, based on this description: {DESC} .

Use the description as the single source of truth. One single wide, slightly elevated view showing the full layout, entrances, pathways and major set pieces.

Real film location scout photograph: true-to-life stone, timber, earth, water and fabric, with wear, dust and age. Natural light, realistic shadows and scale, restrained natural colour grading, mature grounded mood.

Accurate to the period in the description, with no elements from any other period.

Empty location, no people. Not 3D, not CGI, not animated, not painterly, not a collage.

No text, labels, logos, watermarks, borders.
```

## Place sheets with a village style reference (gpt-image-2.5-sunburst, medium)
Both use one approved village still as the style reference (mediaId 9dce436c-ee52-41d6-93e0-5915f69acc5c-0).

### VILLAGE LANE POTTER'S YARD (ref node aiImageGen-21350f62-17d4-41bc-b825-5ba3f73ae048)
```
Photorealistic live-action reference image of VILLAGE LANE POTTER'S YARD, based on this description: {DESC} .

SAME VILLAGE as this approved film still (same whitewashed mud-brick houses, carved door frames, tiled and thatched roofs, light, richness and colour; copy none of its composition or people): @#aiImageGen-21350f62-17d4-41bc-b825-5ba3f73ae048

Use the description as the single source of truth. One single wide view at eye level, slightly raised, looking down the lane so the potter's yard on the left, the house wall on the right and the bend of the lane are all clearly visible.

Real film location scout photograph, 35mm lens: true-to-life earth, clay, timber and fabric, with wear, dust and age. Warm natural afternoon light, realistic shadows and scale, restrained natural grade. Accurate to ancient India (4th century BCE), no elements from any other period.

Empty location, no people. Not 3D, not CGI, not animated, not painterly, not a collage. No text, labels, logos, watermarks or borders.
```

### VILLAGE PATH (ref node aiImageGen-1f25ba66-6f3d-4606-9be1-fbd540e5d315)
```
Photorealistic live-action reference image of VILLAGE PATH, based on this description: {DESC} .

SAME VILLAGE as this approved film still (same whitewashed mud-brick houses, carved door frames, tiled and thatched roofs, the great tree, light, richness and colour; copy none of its composition or people): @#aiImageGen-1f25ba66-6f3d-4606-9be1-fbd540e5d315

Use the description as the single source of truth. One single wide view at eye level, camera at the village entrance at the lower left, looking along the path so that the whole path is clearly visible and open from the foreground to the great tree at the far end, with houses on both sides and a well beside it.

Real film location scout photograph, 35mm lens: true-to-life earth, clay, timber and fabric, with wear, dust and age. Warm natural afternoon light, realistic shadows and scale, restrained natural grade. Accurate to ancient India (4th century BCE), no elements from any other period.

Empty location, no people. Not 3D, not CGI, not animated, not painterly, not a collage. No text, labels, logos, watermarks or borders.
```

## Object sheets (nano-banana-2)

### BROKEN CLAY CART
```
Photorealistic prop reference sheet of BROKEN CLAY CART, based on this description: {DESC} .

Use the description as the single source of truth. Four complete views at the same scale (front, side, back, three-quarter) and one close-up detail. Identical design in every view.

Real handmade film prop photographed in a studio: true material texture, wear and patina, softbox lighting, plain white background.

No hands or people. Not 3D, not CGI, not stylized.

No text, labels, logos, watermarks, borders.
```

### STONE THRONE (ref node aiImageGen-b44a9f10-cf23-4c9f-a66f-5d83b45e4e06 = the village ground still, mediaId 445d0e25-72ff-453a-a185-45ab2c08bbae-0)
```
Photorealistic prop reference sheet of STONE THRONE, based on this description: {DESC} .

The stone is the single flat boulder lying in front of the large tree in this location photograph: @#aiImageGen-b44a9f10-cf23-4c9f-a66f-5d83b45e4e06 . Reproduce exactly that boulder: same low, wide, rounded shape, same flat top, same grey-brown colour, texture and proportions. It is much wider than it is tall, with no backrest, step, seat shape or armrest. Take only the boulder from the photograph, without the tree, houses or cows.

Four complete views at the same scale (front, side, back, three-quarter) and one close-up detail. Identical stone in every view. Real stone photographed in soft light, plain white background.

No hands or people. Not 3D, not CGI, not stylized. No text, labels, logos, watermarks, borders.
```

## Entity -> sheet mapping
| Entity | Entity id | Template | Model | Sheet mediaId |
|---|---|---|---|---|
| CHANAKYA | 7356911f-fa95-4ab6-8796-0ed42466e196 | A | nano-banana-2 | b8861b81-bc50-4716-a9a6-21b66da0ba3a-0 (5 versions) |
| CHANAKYA LOOSE HAIR | 70eab502-6e09-4100-8cf8-dffed7313985 | edit | nano-banana-2 | eff9e558-7ca0-42d0-98c2-75831df7b2f1-0 |
| BOY CHANDRAGUPTA | 6ce470a9-f41b-4bf2-a18c-bfccedf472bc | A child | nano-banana-2 | c34d2c5f-9880-4790-86c6-605810e5bb5e-0 |
| HEADMAN'S SON | e0decd5d-872f-4cfe-946e-a3a4194a571d | A child | nano-banana-2 | a67cdaed-6c6a-43c3-ade0-02408b66bfa5-0 (3 versions) |
| POTTER'S SON | c614a3cc-4a19-431f-950c-06869368bb1d | A child | nano-banana-2 | 5013a39e-8283-41ba-91ec-6e0da723a2bb-0 |
| GUARDIAN | 5b3dfdfc-ba25-487c-870d-d8209654a075 | B | gpt-image-2.5-sunburst | 25ab5568-8e50-4029-a53f-0fabe8a162c8-0 (2 versions) |
| VILLAGE GROUND BESIDE A TREE | a50ef497-7480-4257-a079-cf92a222a38f | C | nano-banana-2 | 445d0e25-72ff-453a-a185-45ab2c08bbae-0 |
| VILLAGE LANE POTTER'S YARD | 708b8eb1-4ea9-4c78-8d20-2a66182dde23 | lane | gpt-image-2.5-sunburst | b95228c9-d67e-4240-a6f4-abfc97e484a7-0 |
| VILLAGE PATH | e4bd70e9-1b36-441d-ab6d-1d8869572d24 | path | gpt-image-2.5-sunburst | 34769e04-2bf4-40c2-951e-1f0fe2136660-0 |
| STONE THRONE | 1efe41f3-3632-4047-93c0-e8104de06383 | object+ref | nano-banana-2 | 09b78861-4a1f-4a26-87fd-69ecbbf4d4d3-0 (2 versions) |
| BROKEN CLAY CART | fe32727c-85f2-4b07-9edd-38a9bb81b6aa | object | nano-banana-2 | c298873f-462d-4eb4-a6a3-5316f27287e3-0 |

## Scene 5 sheets (2026-12-08, gpt-image-2.5-sunburst, 16:9, 1K)
- YOUNG CHANDRAGUPTA: four views plus face inset, photorealistic; CHANDRAGUPTA sheet attached for facial likeness only. Media `edc2ae24-dda0-4ccd-966e-5efdab2dbc6f-0`.
- TAKSHASHILA TRAINING GROUND: empty wide view, pre-dawn. Media `20ab8ea0-e514-4a51-8481-d8403f126898-0`.
- TAKSHASHILA STUDY ROOM: empty wide view, one oil lamp. Media `d5c68c16-48de-42e5-86e2-ac375a0dcc37-0` (had a Buddha figure in a niche); fixed by edit, media `b1579d90-7eb3-4b53-95b6-181ad0adb247-0`.

## Scene 6 sheet (2026-12-08, gpt-image-2.5-sunburst, 16:9, 1K)
- NANDA SOLDIER: four views plus face inset, spear right, shield left; S29 approved frame attached for the uniform only. Media `1dc04960-7332-4e12-8147-168867333030-0`.

## Scene 7 sheets (2026-12-08, nano-banana-2, 16:9, 1K)
- VILLAGE MOTHER: default photoreal character template, unchanged. Media `b9f9d3f8-c988-4283-a7a3-78fb8ef4c4a3-0`.
- HUNGRY CHILD: default photoreal child template, unchanged. Media `853e0c04-2a02-4be3-8148-4b09f1102929-0`.

## Scene 9 sheet (2026-12-09, gpt-image-2.5-sunburst, 16:9, 1K)
- NANDA COMMANDER: four views plus face inset, photorealistic wording replacing the default 3D previs template, no references. Media `5f9089fb-1c8f-43e8-85d3-f7da43e31477-0`. Result: faces, maroon turban, scale breastplate and plain sword consistent across views; not yet owner-approved.

## Scene 9 missing sheets (2026-12-17, owner instructed creation in ScreenWeaver; GENERATED 2026-12-17, nano-banana-2, 16:9, 1K, 7 credits each, 21 total; node <id>-story-gen; media ids: saffron cloth 31c64d72-abe5-410b-aabe-1d5827a23783-0, battle plain e5e6d0e2-782c-4f45-b4c6-c3da9e3dfb3a-0, lamp-lit stage 91cfa63e-d491-4409-b5f3-45c94275d382-0; not yet owner-approved)
Models: nano-banana-2, 16:9, 1K (as Template C and the object template). Wording replaces any default 3D-previs text. No references.

### SAFFRON CLOTH (`7fcbfbdc-fc2d-43bc-854b-38d1a9145a51`, object)
```
Photorealistic prop reference sheet of SAFFRON CLOTH, based on this description: a single length of plain saffron-orange handwoven cotton cloth, about two metres by one metre, soft and slightly crumpled, with a plain unfrayed woven selvedge and lightly frayed short ends, an even saffron-orange colour with natural uneven dye and faint dust, no pattern, no border, no emblem, no writing. Used by Chanakya as a battle signal in the 4th century BCE .

Use the description as the single source of truth. Four complete views at the same scale (folded flat, hanging from one corner, loosely spread on a surface, three-quarter) and one close-up of the weave. Identical cloth in every view.

Real handmade film prop photographed in a studio: true cotton texture, softbox lighting, plain white background.

No hands or people. Not 3D, not CGI, not stylized. No text, labels, logos, watermarks, borders.
```

### PATALIPUTRA BATTLE PLAIN (`c15f02c4-6c69-482d-83ea-6cb62b7be262`, place)
```
Photorealistic live-action reference image of PATALIPUTRA BATTLE PLAIN, based on this description: Pataliputra, 4th century BCE: a wide dusty open plain of the Ganges valley, flat packed earth and dry trampled grass with low scrub, a gentle low ridge on the left and on the right flank, and a small rise to one side with a view of the whole field. On the far horizon a long plain reddish-brown timber palisade with tall square wooden watchtowers and a closed timber city gate. Early morning light, low sun, thin mist and dust, far blue haze. Plain ochre banners on the towers, no emblem.

Use the description as the single source of truth. One single wide, slightly elevated view showing the full layout: the plain, both flank ridges, the rise and the palisade on the horizon.

Real film location scout photograph: true-to-life earth, grass, timber and dust, with wear and age. Natural light, realistic shadows and scale, restrained natural colour grading, mature grounded mood.

Accurate to the period in the description, with no stone fort, no domes, no arches, and no elements from any other period.

Empty location, no people, no animals, no vehicles. Not 3D, not CGI, not animated, not painterly, not a collage.

No text, labels, logos, watermarks, borders.
```

### LAMP-LIT STAGE (`0cf8a000-456e-40f9-abfa-783bc645e130`, place)
```
Photorealistic live-action reference image of LAMP-LIT STAGE, based on this description: a classical Indian theatre stage of ancient India: a low raised wooden platform with two plain carved timber pillars, a plain hand-painted cloth curtain at the back with a simple geometric pattern, a row of small clay oil lamps burning along the front edge of the stage, more hanging lamps, warm flickering amber light, deep shadow beyond the lamps, bare swept floor and woven reed mats laid in rows in the foreground for the audience.

Use the description as the single source of truth. One single wide, slightly elevated view from the audience side showing the whole stage, pillars, curtain, lamps and the mat rows.

Real film location scout photograph: true-to-life timber, cloth, clay and flame, with wear and age. Natural lamplight, realistic shadows and scale, restrained natural colour grading, mature grounded mood.

No statues, no idols, no religious images, no figures painted on the curtain, and no elements from any other period.

Empty location, no people. Not 3D, not CGI, not animated, not painterly, not a collage.

No text, labels, logos, watermarks, borders.
```
