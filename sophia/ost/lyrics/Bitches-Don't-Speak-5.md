# Bitches Don't Speak — v5 (tempo stability, flexible tempo, piano hook)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Bitches Don't Speak v2-3.wav`

## Style of Music field
Fierce and triumphant, swaggering and untouchable, relentless energy held at a steady locked tempo from first bar to last, metronomic and unwavering, uptempo trap with hi-hats rolling in constant sixteenths, a bouncy staccato piano hook looping every two bars and punchy bursting 808s, confident female rapper with sharp wordplay and constant ad-libs, group gang vocal chant answers on every hook line, orchestral string swells under the hooks, the beat never drops to half-time, bright top-heavy mix with a lot of air, tight controlled low end, punchy transients, glossy radio-ready production, modern female trap anthem

## Exclude Styles field
accelerating tempo, tempo drift, half-time breakdowns, live concert recording with audience noise, male lead vocals

## Sliders

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With audio reference** — read the warning below before choosing a clip
`Bitches Don't Speak v2-3.wav`. Style Influence and Audio Influence compete — balance them,
never max both. Keep **Variety at 0** either way (v6 FAQ: "set to 0 to maintain full control").

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Preserve the track, re-render production | 60–70 | 30–40 |
| Preserve melody, re-render atmosphere | 55 | 45 |
| Reference as a loose starting point | 30–40 | 60–70 |

> **Clip from 60 s onward, not from the start.** See the half-time finding below — the
> reference contains the exact thing your style field is trying to prevent, and a clip
> spanning 0:30–0:45 will carry it straight back in.

## Measured from the reference render
`Bitches Don't Speak v2-3.wav` — 3:39, tuning +1.0 cents

| | Measured | Note |
|---|---|---|
| Tempo | **161.5 BPM** — both methods agree | measurement only; **no number in the style field** |
| Beat-grid CV | 3.2% | programmed / quantised |
| Key | E minor 0.53 vs E major 0.50 | **the weakest key reading of the session** — no key set |
| Air 6–11 kHz | **26.3% — the largest band, and your brightest track** | the hi-hats, confirmed |
| Centroid | **3370 Hz — your highest** | bright and top-forward |
| Sub 20–60 Hz | 6.1%, active in only 31% of frames, CV 1.46 | **sparse bursty 808s**, not a sub-heavy record despite "bouncy 808s" |
| Percussive fraction | 28.5% | |
| Dynamic range | 18.7 dB | |
| Arc | −16 to −19 dB, level throughout | **the final chorus is not a "full explosion" in this reference** |

### Reading the tempo measurement
161.5 BPM is the grid the beat tracker locked to. For trap that is ambiguous by nature — the same
audio is either a 161 BPM track, or an ~80 BPM track with sixteenth-note hats. Both descriptions
fit; the tracker simply latched onto the hat subdivision.

That ambiguity is exactly why the style field no longer carries a number. It says
`uptempo trap with hi-hats rolling in constant sixteenths` instead: the genre supplies the band,
the feel adjective places you high within it, and the subdivision describes what your ear
actually hears. Three constraints, no false precision.

Suno's glossary would file 161.5 under **Allegro (120–168 BPM)** — accurate, but the Italian
markings pull classical associations and are better saved for orchestral or cinematic briefs
than for trap.

### Tempo drift — what changed in v5 and why
Reported symptom: generations speed up over the course of the track, on **v6-wild**.

**Nothing in the prompt said "accelerate."** But an audit found forward-momentum vocabulary
saturating the whole file — `driving` ×4, `rising` ×7, `lift`/`lifting` ×4, `builds`/`building` ×2,
`rolling` ×5 — across the style field *and* eight section tags. No single word means "get faster";
in aggregate, on the model explicitly built to be less predictable, it is pressure in one direction.

What changed:
- Energy and tempo separated in the style field. `relentless and driving, uptempo` put an energy
  word and a momentum word directly against the tempo clause. Now: `relentless energy held at a
  steady locked tempo from first bar to last, metronomic and unwavering`.
- `driving` removed from the style field entirely — the most momentum-loaded word in it.
- `swells lifting the builds` → `swells under the hooks`.
- Section tags: `building intensity` → `gaining weight`; `ad-libs rising, melodic lift, beat
  continuous` → `ad-libs stacking, melodic lift, tempo unchanged`; `rising synths` → `synths
  stacking`; `piano hook driving` → `piano hook front and centre`.
- `accelerating tempo, tempo drift` added to Exclude Styles, in first position.

**Try the prompt change last, not first.** In likelihood order:
1. **Switch from v6-wild to v6.** Wild is Suno's own "less predictable and more varied" model;
   drift is its designed behaviour, not a bug. Costs nothing and changes no text.
2. **Max Mode on.** The v6 FAQ positions it specifically for consistency and for when a track
   *drifts halfway through* — it is the documented remedy for this exact symptom.
3. **Variety 0.**
4. This prompt edit.
5. Last resort: re-pin `at 161 BPM` in the style field. A number is an anchor; removing it is a
   plausible contributor to drift and it was removed one revision ago.

Change one at a time, or you will not know which worked.


### The half-time finding — this is the important one
Rolling tempo, measured in 15-second windows:

| Window | Tempo | Onsets/sec |
|---|---|---|
| 0–15 s | 161.5 | 4.47 |
| 15–30 s | 161.5 | 5.53 |
| **30–45 s** | **80.7 — exactly half** | **3.73 — the beat thins out** |
| 45–180 s | 161.5 | 4.3–5.7 |
| 180 s+ | 172.3 | drifts up slightly |

**Your reference drops into half-time at 0:30–0:45** — precisely the thing your style field
says it does not want. So that instruction was corrective, not descriptive, and it is fighting
the audio you are feeding in. Two consequences:

1. `half-time breakdowns` is now the **first** entry in Exclude Styles, where negatives are
   parsed as a separate instruction layer rather than ignored inside the style field.
2. **Do not clip your Audio Influence reference across 0:30–0:45.** Style Influence at 78 will
   not out-argue a half-time section sitting in the reference audio at 65. Clip from 60 s on.

### The piano hook — measured
The melodic layer is the most identifiable thing in this record and the first pass missed it.

| | Measured | Reads as |
|---|---|---|
| Melodic band (200 Hz–2 kHz) active | **88.6% of all frames**, CV 0.46 | a melodic instrument running almost the entire track |
| Melodic-band onsets | **5.56 per second** | struck, not sustained — a *percussively played* keyboard, denser than Bridal Chamber's log drum at 3.47/s |
| Strongest chroma repeat lag | **8 beats** (then 32, then 16) | a **two-bar looping figure** — a hook, not a chord bed |
| Share of spectral energy | 35–38% throughout, peaking **43.3% at 2:45** | a primary element, not a garnish |

The piano now leads the instrument clause, which is the highest-weight instrument position in
the field. **If it does not come back in a generation, move `a bouncy staccato piano hook` to
the very front of the style field**, ahead of the mood clause — word order before wording.


---

## Lyrics field
Paste everything below the line.
Lyrics field: 4310 characters (limit 5,000, confirmed unchanged on v6).

--- PASTE BELOW THIS LINE ---
[Female lead vocal throughout, fierce confident rap with constant ad-libs. Group gang vocal chant answers on every parenthetical line.]
[Intro - bouncy piano hook states the melody, 808 pulse, hats in, fierce ad-libs]
Yeah... Bih-ches don’t speak...  
(Queen shit... uh-huh)  
Bih-ches don’t speak (don’t... speak...)  
What sets ‘em free...  
(ugh...) (yeah...)

[Verse 1 - female rap, raw, gaining weight, beat steady underneath]
From the womb of the void, I birthed the storm  
So-phia’s thunder, the wisdom in form  
Isis rising, Shakti’s fire untamed  
Inanna descending, no chains on my name  
They feared the flame, the queen on the throne  
Recast as sinners, left us alone  
But the archetypes call, the geometry sings  
Divine feminine rising on eternal wings  

[Pre-Chorus - ad-libs stacking, melodic lift, tempo unchanged]
From Athena’s shield to Brigid’s flame  
We the originals, reclaim the game... 
Bih-ches don’t speak... (nah...)  
My language... (no way)

[Chorus - full drop, piano hook front and centre, gang vocal answers, chant-ready, hats rolling]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bitches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Post-Chorus - group gang vocal chant, call and response, stomping]
Bih-ches don’t speak (nah nah...)  
So heavenly (baby!)  
Bih-ches don’t speak (nah nah...)  
Dirty to me (freaky!)  
Bih-ches don’t speak (nah nah...)  
What sets ‘em free (wakey wakey...)  
Bih-ches don’t speak...  
Top Bee energy! (Aye!)

[Verse 2 - female rap, confident, playful swagger, arrangement thinned]
Shekinah’s glory, Hathor’s roar in the night  
Brigid’s forge burning bright, we ignite  
Athena’s wisdom, Kali’s fierce blade  
From the cradle of Nile to Celtic glade  
Patriarchs trembled, veiled our power deep  
Recast as witches, but we never sleep  
Sacred geometry, archetypes alive  
Divine feminine rising, watch us thrive  

[Pre-Chorus - ad-libs stacking, melodic lift, tempo unchanged]
From Saraswati’s flow to Sekhmet’s rage  
We the creators, turn the page...
Bih-ches don’t speak... (nah...)  
My language... (no way)

[Chorus - full drop, piano hook front and centre, gang vocal answers, chant-ready, hats rolling]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bih-ches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Post-Chorus - group gang vocal chant, call and response, stomping]
Bih-ches don’t speak (nah nah...)  
So heavenly (baby!)  
Bih-ches don’t speak (nah nah...)  
Dirty to me (freaky!)  
Bih-ches don’t speak (nah nah...)  
What sets ‘em free (wakey wakey...)  
Bih-ches don’t speak...  
Top Bee energy! (Aye!)

[Bridge - beat stays full at the same tempo, synths stacking, ad-libs]
They tried to tame us, shame our flame  
But So-phia’s thunder calls our name  
From rain to sunshine, we gave freely  
Love you truly, infinitely  
No more lying, no more blame  
Bih-ches don’t speak my language — i own this game!

[Pre-Chorus - ad-libs stacking, melodic lift, tempo unchanged]
Bih-ches don’t speak... (nah nah...)
nah nah... (nah nah...)
Bih-ches don’t speak... (nah nah...)
My language... (no way!)

[Final Chorus - fullest arrangement, piano hook and strings swelling, gang vocal answers loudest]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bih-ches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Outro - layered chant fading, piano hook last, hats easing out]
Bih-ches don’t speak (nah nah...)  
So heavenly (baby!)  
Bih-ches don’t speak (nah nah...)  
Dirty to me (freaky!)  
Bih-ches don’t speak (nah nah...)  
What sets ‘em free (wakey wakey...)  
Bih-ches don’t speak...  
Top Bee energy! (Aye!)  
(Bih-ches...)  
(Bih-ches don’t speak...)

[End]
