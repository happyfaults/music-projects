# Ember's Homecoming — v3 (real instruments, raw vocal, no drop after the solo)

Same approach as `Embers-Homecoming-2.md`, applied to the v3 lyrics. Those add a guitar solo, a drum-fill instrumental before the final chorus, and a different outro. The one deliberate change: **the bridge keeps its energy after the guitar solo.**

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Ember's Homecoming (V4) 2.wav`

## Style of Music field
Raw and intimate, introspective and cathartic, slow unhurried adagio piano ballad in D minor, a warm grand piano recorded close with soft pedal and hammer noise, a small real string section of cellos and violins with audible bow texture, raw unpolished female vocal, close-miked and dry, audible breaths, voice cracking with emotion, fragile in the verses and soaring open-throated on the choruses, strummed acoustic guitar, double bass and soft brushed drums entering in the second verse, a soaring melodic electric guitar solo through a warm tube amp, the bridge staying at full power after the solo and climbing higher, starting as a near whisper and building to a full orchestral climax with timpani rolls and swelling strings, natural hall reverb, clear airy top end, recorded together in a wooden studio room, cinematic orchestral pop ballad

## Exclude Styles field
synthesizers, electronic beats, autotune, heavily processed vocals, cinematic trailer sound design

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With the V4 2 reference**
**The reference has the energy drop you don't want** (see below). At high Audio Influence, Suno will copy it, along with the dull top end.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the melody and arc, rebuild with real instruments, no post-solo drop | **40–50** | 50–60 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep the arrangement nearly as-is | 65+ | **will keep the drop after the solo**; not recommended |

Clip 30–60 s from **before 2:40**: the first verse into the first chorus (0:15–1:15) is the cleanest. Don't clip anything from 3:00–3:30, where the drop is. Under 15 s loops verbatim; over 60 s fragments.

## Measured from the reference render
`Ember's Homecoming (V4) 2.wav` — 4:55, tuning **+2.0 cents**, peak **0.64** (about −3.8 dBFS). The V3-7 render (the Ember's v2 reference) is alongside for comparison.

| | V4 2 | V3-7 (v2) | Note |
|---|---|---|---|
| Tempo | **71.8 BPM** (143.6 double) from 1:30 on | 71.8 | the sparse first 1:30 reads loosely (89–96, 136), which is rubato piano, not a different tempo. "Slow unhurried adagio" stays |
| Beat-grid CV | 4.0% | 4.4% | a loose, human grid again |
| Key | **D minor 0.91** | B♭ major 0.96 | a clear lead over F major (0.62). **A different key from v2, so the field now says D minor** |
| Repeat lag | weak (4 beats, 0.28) | 32 beats (0.53) | through-composed rather than loop-based, so "four-bar" is dropped from the hook tags |
| Onset density | 2.82 per second | 1.85 | |
| Sub 20–60 Hz | 14.6% | 25.3% | much less sub boom than V3-7 |
| Mid 500–2000 Hz | **34.0%** | 20.8% | the voice, piano and guitar range dominates |
| Air 6–11 kHz | **1.6%** | 3.4% | a dull top end, so "warm analog tape" is swapped for "clear airy top end" |
| Dynamic range | **18.1 dB** | 18.7 dB | almost as dynamic as V3-7 |
| Harmonic / percussive | 5.72 | 5.19 | sustained instruments dominate |

### The energy drop after the solo, measured

| Time | Level | What it is |
|---|---|---|
| 2:45–3:10 | −15.3 to −15.8 dB, hi-mid 9.5% | the guitar solo |
| **3:10–3:25** | **−21.5 to −22.9 dB** | **the drop: about 7 dB down for 15 seconds as the bridge starts** |
| 3:25 | −18.2 dB | climbing back |
| 3:30–4:15 | −14.1 to −15 dB, sub up to 29% | drum fills and the final chorus, the loudest part |

Suno often treats a bridge as a breakdown by default, and v1's "passionate thunderous build-up" lets it start low and build. v3 removes that room in four ways:
1. **Bridge tag:** "build-up, the full band stays in at full power straight out of the guitar solo, drums driving, strings and timpani climbing higher with every line". It names a starting level (full power), not just a direction.
2. **Style field:** "the bridge staying at full power after the solo and climbing higher". The same request in both fields.
3. **Solo tag:** "full band driving underneath", so the solo ends at full power and the bridge has something to stay level with.
4. **The acoustic guitar moved out of the bridge.** v1's "gentle acoustic guitar in bridge" invites exactly this drop, so it now strums in verse 2.

**If it still drops:** rename `[Bridge - …]` to `[Build-up - …]`, keeping the same description. "Bridge" carries breakdown associations that "Build-up" doesn't. Change only that, so you can tell whether it worked.

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag in v3 |
|---|---|---|
| 0:00–0:45 | quiet (−27 to −20 dB), no low end at all | intro and verse 1: solo piano, near whisper; "(Hmm...)" kept |
| ~0:50 | sub enters, level up to −17 dB | chorus 1: double bass and low cellos enter |
| ~1:20 | a short gap, −26 dB | between chorus 1 and verse 2 |
| 1:25–2:35 | −16 to −14.6 dB | verse 2 (acoustic guitar and brushed drums), pre-chorus, chorus 2 |
| ~2:40 | a short gap, −26.4 dB | end of chorus 2 |
| 2:45–3:10 | the solo | solo tag rewritten |
| 3:10–3:25 | **the drop** | bridge tag rewritten to prevent it |
| 3:30–4:15 | loudest | drum fills, then the final chorus |
| 4:20–4:51 | quiet again (−24 to −27 dB), no low end | outro: solo piano and voice; the hook returns |
| 4:52 | one last note after a near-silence, then a fade to −55 dB | `[Layered vocal fade, piano echoing into silence]` and the closing line |

### What changed from v1
Everything in Ember's v2's notes applies here too:
- the hype phrases are gone
- each real instrument has a realism cue
- "cinematic trailer intensity" and the "72 BPM" pin are replaced
- the raw vocal is stated in both fields
- the piano hook is tagged at each return

Specific to this version:
- **Key is D minor**, measured from V4 2, not v2's B♭ major.
- **The guitar solo is tagged as a real electric guitar**: soaring and melodic through a warm tube amp, singing bends on a variation of the chorus melody, full band underneath. v1's "[INSTRUMENTAL - guitar solo]" left the tone and the band underneath to chance.
- **The bridge keeps its energy**, as described above.
- **The drum-fill instrumental** names acoustic drum fills and timpani rolls launching the final chorus.
- **"Clear airy top end"** replaces "warm analog tape", because this reference is dull up top.
- **No `[Stop]`** before the final chorus: v3's bridge ends on "YOU EMBRACE THE SILENCE!" and goes straight into the drum fills, so the energy carries through.
- **Lyrics untouched**, apart from straightening curly apostrophes and trimming trailing spaces. The quoted closing line keeps its quotation marks.

---

## Lyrics field
Paste everything below the line.
Style field: 847 characters (limit 1,000) · Exclude: 98 · Lyrics field: 3,950 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Real acoustic instruments: grand piano, string section, acoustic and electric guitar, double bass, acoustic drums, timpani. Solo female lead: raw and unpolished, close-miked and dry, audible breaths, voice cracking with emotion, fragile in the verses, open-throated on the choruses.]

[Intro - solo grand piano states a simple melodic hook, a single cello joins softly underneath]
(Hmm...)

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

[Verse 2 - raw, building intimacy, strummed acoustic guitar and soft brushed drums enter with the double bass]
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

[Guitar Solo - soaring melodic electric guitar through a warm tube amp, singing sustained bends on a variation of the chorus melody, full band driving underneath, no vocals]

[Bridge - build-up, the full band stays in at full power straight out of the guitar solo, drums driving, strings and timpani climbing higher with every line, vocal intensifying]
Every fall a lesson through distance's dance
To appreciate closeness from a fleeting chance
Breathe the separation, let the memory flow
Ember to glow in the silence we know
The silence was never the end of the tune
Just the breath before the light breaks through
A song shaped through fire, carried through lifetimes
Waiting for the moment YOU EMBRACE THE SILENCE!

[Instrumental - thunderous acoustic drum fills and timpani rolls, full band holding, launching the final chorus]

[Final Chorus - full orchestral climax, swelling strings, timpani, full drums, raw soaring vocal]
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
Embers to gold – a light that now glows
Embers to gold...

[Instrumental - the piano hook returns one last time, a single cello underneath]

[Layered vocal fade, piano echoing into silence]
"The lights became one… and their song was silence no more"

[End]
