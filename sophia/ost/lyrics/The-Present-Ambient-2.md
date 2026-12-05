# The Present (Ambient) — v2 (ambient electronica, real instruments where possible, raw vocal)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/The Present [Ambient Electronica] 5.wav`

This was saved six minutes after the LoFi reference, so it's very likely a v4.5 render too. The same notes apply: don't extend or remix the old track itself, and keep Audio Influence moderate so v6 rebuilds the sound. **Unlike the LoFi render, this one does not drift**: it holds about 78 BPM from 2:00 to the end.

## Style of Music field
Transcendent and calm, timeless and cinematic, slow free-flowing ambient electronica that swells gradually, acoustic instruments over a soft analog synth bed, bowed cello and double bass drones, a small string section swelling slowly, harp and celesta arpeggios, felt piano, e-bow guitar swells, a wordless choir, a deep heartbeat pulse on a felt-mallet bass drum, breathy raw female voice, spoken-sung, close-miked and intimate, layered harmonies on the choruses, long natural hall reverb, controlled low end, clear airy top end, vocals clear above the drones, cinematic ambient

## Exclude Styles field
EDM drops, trap beats, 808 bass, autotune, bright supersaw synths

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**Max Mode toggle:** the reference runs **7:45**. The v6 FAQ lists Max Mode for longer tracks. Turn it on if the render cuts off before the outro.

**1 — No audio reference**
Style Influence 75 · Weirdness 40 · **Variety 0**

**2 — With the reference**
Clip **1:00–2:00**: the end of verse 1, the pre-chorus and the first chorus arriving. It's before 2:45, where your new verse 2 and pre-chorus 2 arrangement starts.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the melody and slow arc, rebuild with acoustic instruments | **40–50** | 50–60 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep the arrangement nearly as-is | 60+ | **will keep the synth sub drone and the old verse 2**; not recommended |

## Measured from the reference render
`The Present [Ambient Electronica] 5.wav` — 7:45, tuning **+1.0 cent**, peak **0.71** (about −3.0 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **free time to ~1:15**, then a steady **78–81 BPM** pulse to the end | no drift. "Slow free-flowing" fits; no number in the field |
| Key | F major 0.69, C minor 0.65, C major 0.59 | **ambiguous, so no key in the field** |
| Repeat lag | 4 beats (0.45) and 32 beats (0.44) | a pulsing one-bar arpeggio inside a longer phrase |
| Harmonic / percussive | **8.98** | the least percussive render measured, as ambient should be |
| Sub 20–60 Hz | **31.7%, and active in 85.5% of frames**; up to 62% in the outro | **a near-constant synth sub drone.** It dominates the mix |
| Hi-mid 2–6 kHz | **2.8%** | the voice's clarity range is starved |
| Air 6–11 kHz | **1.2%** | spectral centroid 2,339 Hz, the darkest of any render measured |
| Dynamic range | 9.2 dB | |

**Fidelity problem:** a constant sub drone and almost no top end. The breathy voice and the "crystalline" arpeggios both live in the upper range, and here they're buried under the low end. The fix uses real instruments: the sub-bass pulse becomes a felt-mallet bass-drum heartbeat, and bowed double bass and cello carry the low drone. The field asks for "controlled low end, clear airy top end, vocals clear above the drones".

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag in v2 |
|---|---|---|
| 0:00–0:15 | a pure low drone (spectral flatness 0.0005), no highs, no percussion | intro: bowed cello drone, soft synth bed, distant heartbeat |
| 0:15–1:10 | quiet (−18.5 dB), **no sub**, voice and arpeggios | verse 1: harp and celesta arpeggios, close intimate vocal |
| ~1:15 | the sub enters (30%), a steady pulse begins | pre-chorus and chorus 1: strings swell, wordless choir, heartbeat pulse |
| 2:00–2:40 | chorus 1, −13.3 dB | |
| 2:45–3:30 | the percussive share rises to 22–25% | **verse 2 in the reference**: the rain-like texture. Your new verse 2 tag keeps that idea with felt piano and fingertip percussion |
| 3:30–4:20 | chorus 2, the loudest so far (−12.5 dB) | |
| 4:30 | drops to −19 dB, sub almost gone, brightest window (air 4.8%) | the half-time bridge opening |
| 5:45–7:10 | loudest stretch, −12.2 to −13 dB | the final chorus, long |
| 7:15–7:45 | the outro, sub up to 62%, then a clean fade (−16 → −52 dB) | `[End]` added after your fade-out vocalization |

### Your verse 2 and pre-chorus 2 changes
The reference's verse 2 sits at about 2:45–3:30, so the 1:00–2:00 clip avoids it. Your tags are kept:
- **Verse 2:** "breathy spoken-sung, deeper tone, gentle rain-like texture" stays word for word, with real instruments named for the texture (soft felt piano and fingertip percussion).
- **Pre-chorus 2:** stays exactly as you wrote it, "melodic rise, soulful harmonies", with no swell added. v1's pre-chorus 1 had a synth swell and pre-chorus 2 didn't, and that difference is kept.

### What changed from v1
- **Real instruments wherever an electronic part can be replaced:**

  | Electronic part in v1 | Real instrument in v2 |
  |---|---|
  | evolving pads | bowed cello and double bass drones, a slowly swelling string section, a wordless choir, e-bow guitar swells |
  | crystalline arpeggios | harp and celesta arpeggios |
  | sub-bass pulse | a deep heartbeat on a felt-mallet bass drum |
  | — | felt piano, new |

  **One electronic element is kept on purpose:** "a soft analog synth bed" under everything, so it's still ambient *electronica*.
- **Raw vocal:** breathy, spoken-sung, close-miked and intimate. Autotune is in Exclude Styles.
- **Exclude Styles:** EDM drops, trap beats, 808 bass, autotune, bright supersaw synths. These keep the electronic side soft.
- **Dropped:** "2026 viral meditation/awakening sound journey" (marketing, not sound).
- **"Deep sub-bass" became "deep heartbeat pulse"** in every chorus tag. That's both the real-instrument swap and the fix for the drone that buried the mix. If you miss the electronic weight, put "deep sub-bass pulse" back in the final chorus tag only.
- **The stray comma** in v1's intro tag is gone.
- **`[End]` added** after the fade-out vocalization, plus a one-line voice note at the top.
- **Lyrics untouched**, apart from trimming trailing spaces and straightening curly apostrophes. Your ellipses stay: they set the slow, breathing phrasing.

---

## Lyrics field
Paste everything below the line.
Style field: 579 characters (limit 1,000) · Exclude: 65 · Lyrics field: 4,875 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Solo female voice, breathy and raw. Acoustic instruments over a soft electronic bed.]

[Intro - bowed cello drone, soft synth bed, distant felt-mallet heartbeat]

[Verse 1 - breathy spoken-sung, close and intimate, gentle harp and celesta arpeggios]
You fell asleep alone... you woke up alone
Don't let them direct your first and final frame shown
The black boxes want those sacred opening scenes
First light of consciousness—guard what it means
Your thoughts electric... emotions magnetic too
Broadcasting frequencies... painting worlds brand new
Yang paints what your yin frequency tunes
Attune your vibe—direct your reality toons

[Pre-Chorus - bowed strings swell gradually, soulful harmonies]
Every moment is a choice... a chance to redirect
Your electromagnetic field—what will you project?
Don't let them steal your power... your attention... your flow
Take control of the unwrap — wake up to a new now

[Chorus - lush strings and wordless choir swell, rich layered harmonies, deep heartbeat pulse]
The present from you to you... where past and future meet
Where the sacred fires burn... at the speed of light's heartbeat
Hear freedom ring—a blank canvas refreshing clean
Anything you imagine... painted on reality's screen
The present keeps on giving... light-speed moments arrive
Fresh frames every instant... keeping your vision alive
Open up your present NOW—the genesis is here
The eternal gift refreshing—crystal clear

[Post-Chorus - soft chant with layered ad-libs, e-bow guitar swells, long reverb]
Your vibe attracts your tribe... your field creates your fate
Choose your emotional state—don't wait... don't hesitate
The mirror doesn't lie... reflects the tune you sing
Tap into the thunder perfect mind... unleash your genius wing

[Verse 2 - breathy spoken-sung, deeper tone, gentle rain-like texture of soft felt piano and fingertip percussion]
Attention is your currency... don't leave it unspent
They'll hijack your wrapped focus if you're not present
What you behold becomes you... what you contemplate
Energy in motion... unwrapping your fate
The heart's electromagnetic... sixty times the brain
Broadcasting feelings like present-season rain
They want you lost in yesterday's wrapping paper
Or anxious ‘bout tomorrow... caught in the caper

[Pre-Chorus - melodic rise, soulful harmonies]
Feel it in your heart before it's in your hand
Your inner state creates the outer land
Thoughts without emotion... just bows without the box
But thought plus feeling?... That's the gift that unlocks

[Chorus - gradual emotional swell, strings and choir, rich layered harmonies, deep heartbeat pulse]
The present from you to you, where past and future meet
Where the sacred fires burn at the speed of light's heartbeat
Hear freedom ring—a blank canvas refreshing clean
Anything you imagine painted on reality's screen
The present keeps on giving, light-speed moments arrive
Fresh frames every instant keeping your vision alive
Open up your present NOW—the genesis is here
The eternal gift refreshing—crystal clear

[Post-Chorus - soft chant with layered ad-libs]
Your vibe attracts your tribe... your field creates your fate
Choose your emotional state—don't wait... don't hesitate
The mirror doesn't lie... reflects the tune you sing
Tap into the thunder perfect mind... unleash your genius wing

[Bridge - half-time, emotional spoken word over slowly evolving bowed strings and felt piano]
Die to the old identity... resurrect anew
Unwrap yourself like presents... reveal what's always true
Assume the wish fulfilled—feel it through and through
State akin to sleep... where the deeper you breaks through
Not thousands of years ago... but right here, right now
The Infinite is thinking worlds alive—you are the how
Between waking and sleep... impress your soul
You're both the gift and giver—you are whole...

[Final Chorus - full emotional swell, full strings, rich harmonies and choir, deep heartbeat pulse]
The present from you to you... where past and future meet
Where the sacred fires burn... at the speed of light's heartbeat
Hear freedom ring—a blank canvas refreshing clean
Anything you imagine... painted on reality's screen
The present keeps on giving... light-speed moments arrive
Fresh frames every instant... keeping your vision alive
Open up your present NOW—the genesis is here
The eternal gift refreshing—crystal clear

[Outro - layered vocal fade, bowed strings over the synth bed, gentle heartbeat, soft rain texture]
A perfect mind makes no mistakes—every step's been planned
You are the present that the present holds within its hand
Genesis comes full circle—now you finally see
You've been unwrapping yourself into eternity…
The present… the gift that won't depart
Open it with your heart ...
The present… (the present…)
Always present, neither future nor past...
[Fade out with vocalization]
(Unwrap… unwrap… at last…) (oh…) (ahh…)
[End]
