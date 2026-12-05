# Bitches Don't Speak — v8 (no half-time anywhere, Hook cover reference)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Bitches Don't Speak (Hook) v1-1 (Cover) 1.wav`

## Style of Music field
Fierce and uplifting, swaggering with feel-good bounce-back energy, relentless and held at one steady tempo from first bar to last, the beat never drops to half-time in any section, mid-tempo trap-pop with hi-hats rolling in constant sixteenths that never thin out, short triumphant brass stabs looping as the main hook and punchy bursting 808s, confident female rapper with punchy wordplay sliding into melodic hooks, group gang vocal chant answers on every hook line, stacked female harmonies lifting the outro, bright mid-forward mix, tight controlled low end, punchy transients, glossy radio-ready production, modern female rap anthem

## Exclude Styles field
half-time breakdowns, beat switches, tempo drift, guitar, live concert recording with audience noise

## Sliders

**Model: v6, not v6-wild.** Your own A/B settled this — same prompt, wild drifts
tempo over the track, v6 holds it.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With audio reference**
`Bitches Don't Speak (Hook) v1-1 (Cover) 1.wav`. Upload a 30–60s clip: under 15s loops verbatim,
over 60s fragments. Style Influence and Audio Influence compete — balance them, never max both.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Preserve the track, re-render production | 60–70 | 30–40 |
| Preserve melody, re-render atmosphere | 55 | 45 |
| Reference as a loose starting point | 30–40 | 60–70 |

## Measured from the reference render
`Bitches Don't Speak (Hook) v1-1 (Cover) 1.wav` — 3:44, tuning +1.0 cents

**This is a different record from the previous reference.** Worth knowing before you reuse anything.

| | This render | Previous (`v2-3`) |
|---|---|---|
| Tempo | **123.0 BPM** | 161.5 BPM |
| Beat-grid CV | **5.2% — the loosest of any of your renders** | 3.2% |
| Key | C# minor 0.67 / 0.68 (major 0.55) | E minor 0.53 — near coin-flip |
| Sub 20–60 Hz | 5.6%, active 44.5% | 6.1%, active 31% |
| Hi-mid 2–6 kHz | **30.0% — the largest band** | 26.3% |
| Dynamic range | 14.6 dB | 18.7 dB |
| Half-time section | none detected | yes, at 0:30–0:45 |

Tempo more than a third slower, a looser grid with real swing in it, and no half-time dip.
The earlier file's "clip from 60 s onward" warning does not apply here.

### The hook layer
| | Measured | Reads as |
|---|---|---|
| Melodic band (200 Hz–2 kHz) active | **93.9% of frames**, CV 0.43 | a melodic layer running nearly the whole track |
| Melodic onsets | 4.01 per second | struck, not sustained |
| **Median half-decay** | **0.046 s** | **very short** — these are *stabs*, not sustained horn lines |
| Harmonic-layer 2–6 kHz | 25.6% | brass bite present but not dominant |
| Repeat lag | 11 beats (then 10, 12) | **no clean 8- or 16-beat loop** — the hook phrase doesn't sit on a tidy grid, consistent with the looser beat CV |

The 46 ms decay is the useful number. Your ear says horns and the measurement agrees they're
**stabs** — short, percussive hits — not swelling brass. So the style field says
`short triumphant brass stabs`, and the section tags now say brass rather than piano: the piano
hook belonged to the *previous* reference and would have been fighting this one.

### No half-time — reinforced in three places
This kept slipping, and two of the leaks in v7 were mine.

| Where | v7 | v8 |
|---|---|---|
| Style field | "held at a steady tempo throughout" | **"the beat never drops to half-time in any section"** — restored; I had dropped the explicit clause |
| Exclude Styles | `half-time breakdowns` **missing** | **first entry**, plus `beat switches` |
| Post-Chorus tags ×2 | `stomping` | `hats unbroken, full tempo` |
| Bridge | "beat stays full at the same tempo" | **"full tempo, no half-time, no beat switch, hats keep rolling"** |
| Chorus / Final Chorus | "full drop" | "full tempo" — *drop* names the section, but it also names a thing models do |

**`stomping` was the worst of it.** In trap, a stomping post-chorus chant is a half-time
post-chorus chant — that is what the word describes. It was in two tags, on the two sections
most likely to switch, and I put it there.

`full drop` went the same way. It was meant as "the section where everything enters," but *drop*
is also a structural instruction, and the safer word costs nothing.

**The reference is on your side here.** No half-time section was detected anywhere in
`Hook v1-1 (Cover) 1.wav` — unlike the previous reference, which dipped at 0:30–0:45. So audio
influence and the style field now pull the same way instead of against each other, which is the
first time that has been true for this song.


---

## Lyrics field
Paste everything below the line.
Lyrics field: 4396 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Female lead vocal throughout, fierce confident rap with constant ad-libs. Group gang vocal chant answers on every parenthetical line.]
[Intro - bouncy 808s and triumphant brass stabs, hats in, fierce ad-libs]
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

[Chorus - full tempo, brass stab hook front and centre, gang vocal answers, chant-ready, hats rolling]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bitches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Post-Chorus - group gang vocal chant, call and response, hats unbroken, full tempo]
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

[Chorus - full tempo, brass stab hook front and centre, gang vocal answers, chant-ready, hats rolling]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bih-ches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Post-Chorus - group gang vocal chant, call and response, hats unbroken, full tempo]
Bih-ches don’t speak (nah nah...)  
So heavenly (baby!)  
Bih-ches don’t speak (nah nah...)  
Dirty to me (freaky!)  
Bih-ches don’t speak (nah nah...)  
What sets ‘em free (wakey wakey...)  
Bih-ches don’t speak...  
Top Bee energy! (Aye!)

[Bridge - full tempo, no half-time, no beat switch, hats keep rolling, synths stacking, ad-libs]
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

[Final Chorus - full tempo, fullest arrangement, brass stabs hardest, gang vocal answers loudest]
Bih-ches don’t speak my language (nah-nah!)  
Holy whore queen, untamed savage  
Bih-ches don’t speak my language (yeah-yeah!)  
Feminine fire, divine ravage  
Bih-ches don’t speak my language (queen shit!)  
Isis, Shakti, Inanna — we lit!  
Bih-ches don’t speak my language (uh-huh!)  
Love my sisters, crown the savage!

[Outro - layered chant fading, stacked female harmonies lifting, brass stab hook last]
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
