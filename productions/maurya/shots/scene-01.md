# Scene 1 shot prompts (ScreenWeaver shot action text)

Export of 2026-12-07. Format: heading = label, shot size, camera movement, duration; then the prompt text. Entity tokens are written as handles (`@characters.x`, `@places.x`, `@objects.x`); `{{VO:...}}` marks the Hindi narration or dialogue paragraph in [[../story/scene-01]] that starts with those words. `python3 -I tools/compile_prompts.py` expands both to the exact text ScreenWeaver receives.

Letter shots (S1A, S3A ...) are ScreenWeaver continuations: they keep later labels unchanged but inherit the chain head's size and camera in ScreenWeaver, so their text states the framing. Headings give the intended size and movement.

## S1 | extreme-long | crane | 5.1s 
A very high bird's-eye view of a richly textured relief map of ancient India, filling the frame: the snowy Himalaya across the north, broad rivers, the whole peninsula narrowing into the sea with an island off its southern tip. The land is divided into nine kingdoms, each tinted its own colour. In the middle of each one a different king in his own royal dress sits still on his own distinct throne, a flag of his colour flying beside him. The camera cranes slowly down over the map while the flags ripple, at @places.kingdoms_of_ancient_india_and_north_western_pass. No writing or labels. Voice-over (V.O., deep, slow, building): "{{VO:कल्पना कीजिए}}"

## S1A | extreme-long | crane | 1.2s 
The immense riverside capital of Magadha stretches to the horizon at dawn where two wide rivers meet, a magnificent timber palace of pillared halls under gabled timber roofs, many-storeyed mansions and broad avenues inside long palisades and watchtowers, deep red banners, boats on the misty water and flocks of birds crossing the sky at @places.magadha_kingdom. The voice-over continues.

## S2 | extreme-long | pan-right | 1.2s 
A vast sweep of Gandhara in clear morning light: a prosperous city of fine stone and carved timber buildings, a great hall on the high ground, a strong gateway and indigo banners among dry ochre and olive hills, drifting clouds, circling birds and the distant blue north-western mountains at @places.gandhara_kingdom. The voice-over continues.

## S3 | extreme-long | pan-left | 1.2s 
The prosperous capital of Avanti in warm late afternoon: a timber-pillared royal palace under pitched tiled roofs and fine multi-storey mansions behind a massive reddish-brown earthen rampart beside a winding river, saffron-yellow banners, a rich market avenue with coloured awnings, black-soil fields, bullock carts and birds heading home at @places.avanti_kingdom. The voice-over continues.

## S3A | medium | truck-right | 3.6s 
Medium shot, camera trucking right: at night in a lamp-lit timber council chamber, @characters.dhananda kneels over a large sand map of rivers and clay forts and pushes a line of red stones to block the border, while an old minister points at an enemy fort and a general crouches beside him, at @places.magadha_kingdom. The voice-over continues.

## S4 | extreme-long | crane | 4.3s 
@characters.alexander, seen from behind, leads a vast marching army of spears and horses stretching to the horizon through the dust of @places.north_western_mountain_pass under a copper sky. The voice-over continues.

## S4A | long | dolly-out | 2.8s 
Long shot, camera pulling back: an abandoned Greek camp at dusk with no people: cold fire pits, a broken wheel, hoofprints leading west and filling with blown dust, at @places.north_western_mountain_pass. The voice-over continues.

## S5 | medium-long | dolly-in | 4.7s 
On a high ridge above a vast land of cities and rivers, seen three-quarter from the front: @characters.chanakya, plain-robed, his long tuft hanging loose, his face hurt and resolute; beside him @characters.boy_chandragupta in a simple cotton tunic looks up at him, at @places.kingdoms_of_ancient_india_and_north_western_pass. The voice-over continues.
