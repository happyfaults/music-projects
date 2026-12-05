# Ember's Homecoming — v2 (real instruments, raw vocal)

## Audience Influence Reference
Primary: `/Users/kt/Downloads/sophia-ost/Ember's Homecoming (V3) 7 (Cover) 5-1.wav`

Also listed in v1: `/Users/kt/Downloads/sophia-ost/Bodies on the Dance Floor (RISE UP Edit) (Cover) 1.wav`. **Recommended: don't use it here.** It's a different song in a different key and tempo, built on heavy drums and sub-bass (see the measurements below). Paired with this ballad, it would pull the render toward a dance track.

## Style of Music field
Raw and intimate, introspective and cathartic, slow unhurried adagio piano ballad in B-flat major, a warm grand piano recorded close with soft pedal and hammer noise, a small real string section of cellos and violins with audible bow texture, raw unpolished female vocal, close-miked and dry, audible breaths, voice cracking with emotion, fragile in the verses and soaring open-throated on the choruses, fingerpicked acoustic guitar with string squeaks in the bridge, double bass and soft brushed drums entering in the second verse, starting as a near whisper and building to a full orchestral climax with timpani rolls and swelling strings, natural hall reverb, warm analog tape, recorded together in a wooden studio room, cinematic orchestral pop ballad

## Exclude Styles field
synthesizers, electronic beats, autotune, heavily processed vocals, cinematic trailer sound design

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With the Ember's reference**
This is the strongest reference measured so far: the most dynamic render of any song (18.7 dB), a looser, more human grid, and a healthy top end. It can carry more weight than the Nobodies references.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the melody and arc, rebuild with real instruments and a rawer vocal | **50–60** | 40–50 |
| Keep the arrangement nearly as-is | 65–75 | 25–35 — will also keep its sub-bass boom and smoother vocal |
| Reference as a loose starting point | 30–40 | 60–70 |

Clip 30–60 s. For the vocal, clip from the quiet first verse (0:15–1:00), where it is most exposed. For the arc, clip across the first chorus entry at about 1:00. Under 15 s loops verbatim; over 60 s fragments.

## Measured from the reference render
`Ember's Homecoming (V3) 7 (Cover) 5-1.wav` — 5:08, tuning **+2.0 cents**, peak **0.58** (about −4.8 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **71.8 BPM** (143.6 double) | v1's "72 BPM" landed. It sits inside Suno's Adagio band (66–76), so the field now says "slow unhurried adagio" and the number lives here instead |
| Beat-grid CV | **4.4%** | the loosest grid measured (Nobodies takes 2.5–2.8%). That's more human feel, which helps the real-instrument sound |
| Key | **B♭ major 0.96** | the strongest key reading of any render; its relative, G minor, is next at 0.76. **Set in the field** |
| Repeat lag | 32 beats at 143.6 (0.53) | a four-bar phrase at 72: the piano hook is written as four bars |
| Onset density | 1.85 per second | |
| Sub 20–60 Hz | **25.3%** | heavy for a piano ballad. It arrives at 1:00 and sits at 25–32% through every full section, which sounds like a sub-bass or trailer boom rather than a double bass. "Cinematic trailer intensity" is the likely cause, so it's replaced with an orchestral climax, and trailer sound design goes in Exclude Styles |
| Hi-mid 2–6 kHz | 7.3% | rising to 9–11.5% in the second half |
| Air 6–11 kHz | 3.4% | a healthy top end |
| Dynamic range | **18.7 dB** | **the most dynamic render measured** (next best: Give It, Shake It at 15.3). "Starting as a near whisper and building" keeps that arc |
| Harmonic / percussive | 5.19 | piano, strings and voice; drums are a minor part |

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag in v2 |
|---|---|---|
| 0:00–0:12 | near silence (−36.5 dB) with a noise-like texture, possibly room tone or an ambient pad | intro: solo piano states the hook, a single cello underneath |
| 0:15–1:00 | quiet (−25 dB), **no low end at all** (sub 0.0%): piano and voice | Verse 1: near whisper, solo piano only |
| ~1:00 | sub jumps to 20–32%, level up to −16 dB | Chorus 1: double bass and low cellos enter. These are the real instruments meant to replace the sub boom |
| 1:45–2:20 | drum share up to 23–26% | Verse 2: soft brushed drums enter with the double bass |
| 2:45–3:40 | loudest stretch so far (−15.4 dB) and brightest (hi-mid 8–11.5%) | Chorus 2 and the bridge build |
| ~3:45 | a dip to −20.9 dB with the low end gone (sub 9%) | **new `[Stop]`**: everything falls away for the "(oh...)" after "YOU EMBRACE THE SILENCE...", then the final chorus crashes in |
| 4:00–4:20 | full again, −15.6 dB | Final Chorus: full orchestral climax |
| 4:30–5:08 | quiet again (−24 dB), no low end | Outro: solo piano and voice; the hook returns one last time |
| 5:02–5:08 | a clean fade, −20 → −59 dB | `[End]` |

### The second reference, measured
`Bodies on the Dance Floor (RISE UP Edit) (Cover) 1.wav` — 4:55

| | Bodies | Ember's | |
|---|---|---|---|
| Tempo | 95.7 BPM | 71.8 | different |
| Key | E minor 0.87 | B♭ major 0.96 | the two tonics are a tritone apart, the clashing interval |
| Sub 20–60 Hz | 38.4%, up to 61% | 25.3% | far more low end |
| Drum share | up to 52% | up to 26% | twice the drums |
| Harmonic / percussive | 3.08 | 5.19 | |

Using both would push against every choice in the style field. If what you want from it is the late lift, the bridge and final chorus tags already ask for it with real instruments.

### What changed from v1
- **The style field describes the players, not the hype.**
  - Dropped "2026 viral TikTok awakening anthem" and "radio-ready for late-night listens": they describe marketing, not sound.
  - Dropped "introspective cathartic lyrics": the mood words now lead the field instead.
  - Dropped "72 BPM": it's replaced by "slow unhurried adagio", and the measured number is in the table above.
- **Real instruments, each with a realism cue:**
  - grand piano recorded close with pedal and hammer noise
  - a small string section with audible bow texture
  - fingerpicked acoustic guitar with string squeaks
  - double bass, brushed drums and timpani
  - a wooden studio room and analog tape
- **"Cinematic trailer intensity" replaced** by "building to a full orchestral climax with timpani rolls and swelling strings". The trailer phrase most likely produced the synthetic sub boom.
- **Raw vocal, described in the style field and again in the performer note** at the top of the lyrics: close-miked and dry, audible breaths, voice cracking, fragile in the verses and open-throated on the choruses. Autotune and heavy vocal processing are in Exclude Styles.
- **The word "live" is avoided** ("real string section", "recorded together in a wooden studio room"), after the concert problem on Nobodies.
- **The piano hook is tagged at every return.** v1 asked Suno to "repeat at key moments", but Suno can't plan ahead like that. Each chorus tag now ends with "the piano hook returns", and the closing instrumental brings it back by name.
- **"Gentle acoustic guitar in bridge"** moved into the bridge tag, where the bridge is actually defined.
- **New `[Stop]` before "(oh...)"**: the reference already drops out there, and it fits the "embrace the silence" line.
- **Lyrics untouched**, apart from straightening curly apostrophes and trimming trailing spaces.

---

## Lyrics field
Paste everything below the line.
Style field: 755 characters (limit 1,000) · Exclude: 98 · Lyrics field: 3,647 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Real acoustic instruments: grand piano, string section, acoustic guitar, double bass, acoustic drums, timpani. Solo female lead: raw and unpolished, close-miked and dry, audible breaths, voice cracking with emotion, fragile in the verses, open-throated on the choruses.]

[Intro - solo grand piano states a simple four-bar melodic hook, a single cello joins softly underneath]

[Verse 1 - near whisper, solo piano only, breathy close vocal]
I wandered the furnace where shadows take hold
Forgotten the flame that once warmed my soul
Life on this Earth, a forge of the heart
Uncomfortable fire, tearing me apart
Ember to glow, from light to the dark
The song that was silenced now beats in the spark

[Pre-Chorus - cellos and violins swell gently under the piano]
Every scar was a whisper, every ache a key
Unlocking the silence that was never me

[Chorus - emotional swell, double bass and low cellos enter, strings rising, vocal opening up, the piano hook returns at the end]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone
No longer ashamed, we breathe to thrive
No longer blamed, we no longer cry
Serenity takes hold – as embers become gold
Silence unfolds a light that now glows

[Verse 2 - raw, building intimacy, soft brushed drums enter with the double bass]
The world spun its stories of loss and of gain
But under the ashes, the memory remained
Furnace of trials, where the weak become strong
The song that was silenced now fills every wrong
Light to the ember, the glow in the pain
The robe of the flame wrapping home once again

[Pre-Chorus - rising piano arpeggios, voice cracking]
Every tear was a river, every night a door
Leading back to the fire we can't ignore

[Chorus - bigger swell, full acoustic drums and strings, vocal soaring, the piano hook returns at the end]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone
No longer ashamed, we breathe to thrive
No longer blamed, we no longer cry
Serenity takes hold – as embers become gold
Silence unfolds a light that now glows

[Bridge - fingerpicked acoustic guitar joins the piano, then a passionate thunderous build with timpani rolls, rising strings and drums]
Every fall a lesson through distance's dance
To appreciate closeness from a fleeting chance
Breathe the separation, let the memory flow
Ember to glow in the silence we know
The silence was never the end of the tune
Just the breath before the light breaks through
A song shaped through fire, carried through lifetimes
Waiting for the moment YOU EMBRACE THE SILENCE...
[Stop - everything falls away for a breath, solo raw voice]
(oh...)

[Final Chorus - full orchestral climax crashes in, swelling strings, timpani, full drums, raw soaring vocal]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone
No longer ashamed, we breathe to thrive
No longer blamed, we no longer cry
Serenity takes hold – as embers become gold
Silence unfolds a light that now glows

[Outro - the band falls away, solo piano and voice, intimate again]
Embers to gold – a light that now glows
Embers to gold... (a light that now glows)
Embers to gold...

[Instrumental - the four-bar piano hook returns one last time, a single cello underneath]

[Layered vocal fade, piano echoing into silence]
The lights became one… and their song was silence no more

[End]
