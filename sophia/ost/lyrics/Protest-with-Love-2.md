# Protest with Love — v2 (signal chain: quality, fidelity, realism)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Protest with Love (Supernova) V9-1 (V2-1) (Cover) 3.wav`

## Style of Music field
Studio recording, euphoric yet heartbreaking, uplifting and hopeful, a cinematic hyperpop anthem with a half-time feel, solo female lead with a raw emotional voice, breathy and fragile in the verses, soaring into a powerful belt with a cracking emotional break on the choruses, natural vibrato and audible breaths, slow sung melodies throughout, catchy singalong hooks, big hyperpop drops led by shimmering synths and glitchy 808s with a tight controlled low end, a pulsing synth, punchy kick and snare cutting through, subtle string swells low in the mix, ad-libs on the later choruses, gang-vocal chants recorded in the studio, vocals crisp and upfront, bright airy top end, wide stereo, polished modern pop

## Exclude Styles field
live concert recording, crowd noise and applause, rap, autotune, muffled vocals

## Sliders

**Model: v6, not v6-wild** (wild drifts tempo). Variety **0**.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**. Weirdness is a notch lower than usual because realism is the goal.

**2 — With audio reference**
The reference has a very dark top end and a heavy 808 sub (see below). At high Audio Influence, Suno will copy the buried vocal and the sub wall.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the melody and arrangement, rebuild the sound | **40–50** | 50–60 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep it nearly as-is | 60–70 | 30–40 — will also keep the dull top end and the sub wall |

Clip **0:55–1:35** (pre-chorus into chorus 1 and the post-chorus): that's where the hook and the drop live. Under 15 s loops verbatim; over 60 s fragments.

**Max Mode toggle** (the app switch, not words in the style field): the reference is itself a Cover, and the v6 FAQ lists Max Mode for Covers and style transfers. Turn it on when you cover or style-transfer from this render.

## Measured from the reference render
`Protest with Love (Supernova) V9-1 (V2-1) (Cover) 3.wav` — 4:02, tuning **−1 cent**, peak **0.56** (about −5.1 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **132.5 BPM grid, felt at 66** | every window reads 132.5 or 66.3, with a weaker 88 (a triplet grouping, likely the glitch rhythms). Steady, no drift. A slow sung melody over a 132 grid is a **half-time feel**, which is now in the field; no number goes in |
| Beat-grid CV | 4.0% | |
| Key | **ambiguous** — B♭ major 0.80, F major 0.78, D minor 0.77 | three-way tie, so **no key in the field** |
| Repeat lag | 32 beats (0.51) | an eight-bar phrase at 132, four bars at the felt 66 |
| Sub 20–60 Hz | **44.7%** overall, **59–70% in the final chorus** | the 808 sub swallows the final chorus. Hence "tight controlled low end" and capped Audio Influence |
| Hi-mid 2–6 kHz | **3.6%** | **the fidelity problem.** Vocal presence and consonants live here; the vocal is buried |
| Air 6–11 kHz | **1.2%** | no shimmer, no breath detail. Hence "bright airy top end", "vocals crisp and upfront", "audible breaths", and "muffled vocals" excluded |
| Harmonic / percussive | 5.82 | soft drums. Drum share falls to **7–11%** in the final chorus, so the "explosion" is mostly sub. Hence "punchy kick and snare cutting through" |
| Dynamic range | **15.2 dB** | healthy; the build has room to land |
| Onset density | 2.41 per second | |

### Section map
Estimated from loudness, drum share and the spectrum in 10-second windows. Times are approximate.

| Time | What the audio does | v2 tag |
|---|---|---|
| 0:00–0:10 | quiet (−26 dB), **no sub at all** | intro: hook alone, soft vocal, no drums yet |
| 0:10–0:30 | the 808 sub swells in (49–51% sub), still almost no drums | "then a deep 808 sub swells in" |
| 0:30–0:55 | verse 1; drums come in around 0:40 | "half-time beat building underneath" |
| 1:05–1:25 | chorus 1, loudest so far (−15.1 dB) | massive synth and 808 drop |
| 1:30–1:40 | **stripped: sub drops to 0%**, −20 dB | verse 2 "stripped back … the beat returning halfway" |
| 2:05–2:25 | chorus 2 (−15.5 dB) | even bigger drop |
| 2:30–2:50 | **drums almost gone (3%)**, sub 61%: a sub swell under the vocal | bridge "drums drop out … deep sub swell" |
| ~2:55 | deepest mid-song dip, −25.5 dB | the breath before the dance break |
| 3:00–3:45 | dance break into the final chorus, loudest (−13.8 dB at 3:40) but drum share only 7–11% | final chorus asks for "punchy drums cutting through" |
| 3:50–4:02 | sub drops out, −28 to −31 dB, clean decay to −51 dB at the last sample | outro fade, then `[End]` |

## What changed from v1

### Style field
- **"Studio recording" leads the field.** The lyrics are full of crowd triggers (streets, march, block party, "sing and dance in the street", "gather and sing"), so the live-concert guard goes first, and "live concert recording, crowd noise and applause" is excluded.
- **"Sia-style" translated.** Artist names are banned from v6 prompts and can be stripped silently. It's now described by what it contributes: a raw emotional voice, breathy and fragile in the verses, soaring into a powerful belt with a cracking emotional break on the choruses.
- **Realism for the voice:** natural vibrato, audible breaths, and autotune excluded.
- **Orchestra dialled back** (after the first renders came out too orchestral): the drops are now led by synths and 808s. Brass is gone, and strings are only "subtle string swells low in the mix", placed late in the field so they carry little weight. "Massive orchestral drops" and the named string orchestra and brass section are removed.
- **"No rapping" moved to Exclude** as "rap". A negative written in the style or lyrics field still puts the word in front of the model. The positive version, "slow sung melodies throughout", stays in the field.
- **Hype removed:** "instant TikTok viral potential" and "addictive". "Viral chant hook" became "chantable singalong hook".
- **Fixes from the measurements:** half-time feel, tight controlled low end, punchy kick and snare cutting through, vocals crisp and upfront, bright airy top end.

### Lyrics field
- **Performer note added** at the top, stating the vocal setup positively, with the male voice limited to the later-chorus ad-libs.
- **Every tag rewritten without "Sia-style" or "no fast rapping"** and matched to the section map: intro without drums, stripped verse 2, drumless bridge over a sub swell, punchy drums on the final chorus.
- `[instrumental - massive dance break]` became `[Dance Break - …]`, since it carries one chanted "(Love, love...)" line.
- Post-chorus chants are "gang vocals in the studio".
- `[End]` added.
- **Lyrics untouched**, apart from trimming trailing spaces, removing a double space ("remember, you're"), and making every ellipsis three dots. Your "Trig-gers" and "Pro-test" hyphenations are kept.

---

## Lyrics field
Paste everything below the line.
Style field: 709 characters (limit 1,000) · Exclude: 79 · Lyrics field: 4,751 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording. Solo female lead: raw and emotional, breathy and fragile in the verses, soaring into a powerful belt with a cracking emotional break on the choruses, natural vibrato, audible breaths, every line sung slowly and melodically. A male voice on the ad-libs in the later choruses only. Chants and ad-libs are gang vocals recorded in the studio.]

[Intro - a simple melodic hook alone, soft breathy female vocal, close and intimate, no drums yet, then a deep 808 sub swells in]
Imagine...
If we all just got together...
Sing and dance in the street...
(Love, love...)
(Imagine...)

[Verse 1 - breathy fragile female vocal, layered, slow sung melody, half-time beat building underneath]
Today on the streets, we march with the pain
Anger and banners, screaming the blame
Wars, injustice, the climate's cry
Government shadows, we wonder why
But holding the hurt just keeps it alive
The energy mirrors what we survive
What you resist persists in the night
What you release invites in the light

[Pre-Chorus - slow sung melody climbing, rising synths, ad-libs]
Nothing you force changes what's out there
The path clears when you reflect care
Till then... let's hit the block party
United with friends and family (aye!)

[Chorus - massive synth and 808 drop, soaring female belt, chantable singalong hook]
Come on, come on, turn the love up high
It's Friday night, leave the past behind
Come join us, sing and dance in the street
Feel the love bring them to their knees
No more resistance... no fight tonight
Trig-gers reveal the hidden light
Let love... heal what divides us
Pro-test with love...

[Post-Chorus - chant hook, slow sung melody, gang vocals in the studio answering on the ad-libs]
Love, love — pro-test with love (boom!)
Gather and sing (la la...)
Love, love — pro-test with love (boom!)
Dance in the ring (cha cha...)
Love, love — pro-test with love (boom!)
Peace from within (bless up!)
(Love, love...) (Imagine...)

[Verse 2 - stripped back, breathy close vocal over soft synths, the beat returning halfway]
History's ashes remind the deniers
Fighting with fire only inflames higher
The mirror reflects your state, clear as day
Anger feeds the beast, blocks every way
What can you do when your voice has no sway
No money, no power, no fame to hold play
But remember, you're a shooting star
Empires fall with one beat of your heart

[Pre-Chorus - bigger synth build, vocal climbing]
What we fear can't be silenced by control
Let go to hear the power in the soul
Till then... let's hit the block party
United with friends and family (aye!)

[Chorus - even bigger drop, full synths and glitchy 808s, soaring belt, male ad-libs]
Come on, come on, turn the love up high
It's Friday night, leave the past behind
Come join us, sing and dance in the street
Feel the love bring them to their knees
No more resistance... no fight tonight
Trig-gers reveal the hidden light
Let love... heal what divides us
Pro-test with love...

[Post-Chorus - chant hook, slow sung melody, gang vocals in the studio answering on the ad-libs]
Love, love — pro-test with love (boom!)
Gather and sing (la la...)
Love, love — pro-test with love (boom!)
Dance in the ring (cha cha...)
Love, love — pro-test with love (boom!)
Peace from within (bless up!)
(Love, love...) (Imagine...)

[Bridge - drums drop out, emotional falsetto over a soft synth pulse and a deep sub swell, building]
Don't call me a dreamer — we're the awakened ones
When we come together, sing and dance as one
We leave the past behind — build a better place
As above, so below — love's eternal grace
The fall is done — the rising has begun... (aye!)

[Dance Break - glitchy 808s and shimmering synths, full energy, one chanted ad-lib]
(Love, love...)

[Final Chorus - biggest drop, full synths and glitchy 808s, a soft string swell underneath, soaring belt with an emotional break, punchy drums cutting through, male ad-libs]
Come on, come on, turn the love up high
It's Friday night, leave the past behind
Come join us, sing and dance in the street
Feel the love bring them to their knees
No more resistance... no fight tonight
Trig-gers reveal the hidden light
Let love... heal what divides us
Pro-test with love...

[Post-Chorus - chant hook, slow sung melody, gang vocals in the studio answering on the ad-libs]
Love, love — pro-test with love (boom!)
Gather and sing (la la...)
Love, love — pro-test with love (boom!)
Dance in the ring (cha cha...)
Love, love — pro-test with love (boom!)
Peace from within (bless up!)
(Love, love...) (Imagine...)

[Outro - the beat drops out, layered vocals fading over a soft synth pulse]
Love, love... (Family and friends...)
Love, love... (Dancing and sing...)
Love, love... (Peace from within...)
Imagine...
(Love, love...) (Imagine...)

[End]
