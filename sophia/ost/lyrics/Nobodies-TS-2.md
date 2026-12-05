# Nobodies (TS) — v2 (studio band, real instruments)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Nobodies V5 (TRACK 2-2) 3.wav`

## Style of Music field
Dark and seductive, hypnotic and menacing, heavy stomping mid-tempo grunge rock in E-flat minor played by a real four-piece band tracked together in the studio, thunderous hard-hitting acoustic drums front and center with a pounding kick and a huge cracking snare, explosive tom fills announcing every chorus, a hypnotic fingered electric bass riff locked to the kick, thick down-tuned electric guitars through cranked tube amps doubled left and right, dark seductive baritone male lead, raw and unpolished, crooning low in the verses and roaring full-throated on the choruses, gang-vocal shouts, quiet brooding verses exploding into loud choruses, human feel slightly behind the beat, booming room-mic'd drums in a big wooden studio room, gated-reverb tom fills, open crashing cymbals, warm analog tape, anthemic alternative rock

## Exclude Styles field
live concert recording, crowd noise and applause, synthesizers, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (best for real instruments)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
The V5 render plays on a tight programmed-sounding grid and is heavily compressed (see below). At high Audio Influence, Suno will reproduce that instead of a real band. Keep the style field in charge:

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the riff and melody, rebuild it as a real band | **40–55** | 45–60 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep the arrangement nearly as-is | 60–70 | 30–40 — will also keep the programmed feel |

Clip 30–60 s around the bass riff rather than from the start. Under 15 s loops verbatim; over 60 s fragments.

## Measured from the reference render
`Nobodies V5 (TRACK 2-2) 3.wav` — 3:51, tuning **+3.0 cents**, peak **0.56** (about −5.1 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **107.7 BPM**, every window from 0:00 to 3:30 | steady; "stomping mid-tempo" covers it, so no number goes in the style field |
| Beat-grid CV | **2.6%** | quantized-tight. A live drummer drifts more, hence "human feel slightly behind the beat" |
| Key | **E♭ minor, 0.60** | clear lead over E♭ major at 0.38; **set in the field** |
| Repeat lag | **8 beats, 0.63** — the strongest loop measured so far | a two-bar riff; the hypnotic bass works |
| Onset density | 1.29 per second | sparse, riff-driven |
| Bass 60–250 Hz | **49.6%** | half the energy is the bass guitar, as intended |
| Sub 20–60 Hz | 8.0% | bass guitar territory rather than 808 territory |
| Hi-mid 2–6 kHz | 14.0% | |
| Air 6–11 kHz | **2.1%** | almost no cymbal shimmer or room air; real kits and rooms live here |
| Dynamic range | **8.1 dB** | heavier compression than Syncy-Linky (11.7), which v2 called your most compressed |
| Harmonic / percussive | 3.54 | the sound is mostly sustained tones (bass and guitar) rather than drum hits |

### The "explosion" isn't landing
After the intro, the five-second windows sit between −16.6 and −20.1 dB. The only clear dips are around 1:30 (−23.0) and 2:10 (−24.8), probably the instrumental break and the solo lead-in. The final chorus from 3:00 is only about 1–2 dB louder than the rest. The choruses play at the same density as the verses.

Grunge has its own fix built into the genre: **quiet-loud dynamics**. That phrase describes an arrangement, not a production technique, so it goes in the style field. In the lyrics field the verses are stripped to bass, drums and a clean guitar, and the choruses bring in the full wall of distorted guitars.

### The ending is clean
Over the last six seconds: −25.6 → −31.9 → −40.7 → −50.1 dB, with the final half-second peaking at 0.010. A proper fade with no cut-off and no spike at the end. `[Fade out]` and `[End]` are added so the ending is asked for rather than left to chance.

### Drums you remember (from two reference records)
Two famous drum parts, translated into words Suno can use. Neither song or artist is named in the prompt.

**What makes them memorable:**
- **The withheld entrance.** One song holds its real drums back for 3:40 behind a quiet drum machine, then they arrive with a ten-note tom fill into a backbeat. The shock is the absence before it.
- **The huge room.** Both records put room microphones far back from the kit: Neumann U87s about 15 ft away on one, 15–18 ft on the other. One also crushed its room mics with heavy compression and a noise gate, which is the famous gated sound.
- **A fill that announces the band.** The other song opens on a guitar riff, then a flammed snare fill brings the whole band in.
- **Simple, hard-hit grooves.** Verses stay plain kick and snare locked to the bass. The choruses explode, and the outro ends on single snare hits on every beat.

**Where it goes in TS-2:**
| Idea | Style field | Lyrics field |
|---|---|---|
| Drums lead | moved ahead of bass and guitar: "thunderous hard-hitting acoustic drums front and center, pounding kick, huge cracking snare" | "pounding drums" in every chorus tag |
| Fill announces the band | "explosive tom fills announcing every chorus" | intro: flammed snare fill brings the band in |
| Withheld entrance | | bridge: drums drop out completely; new `[Drum Fill]` section brings them back with a gated tom fill into the final chorus |
| Huge room | "booming room-mic'd drums in a big wooden studio room, gated-reverb tom fills" | |
| Simple verses, single-hit outro | | verses: simple kick and snare locked to the bass; outro: slow lone snare hits on every beat |

The reference shows why this matters. V5's drums barely register: drum hits are a small share of the sound next to sustained notes (3.54 to 1), there are only 1.29 note onsets per second, and there's almost no cymbal air (2.1%).

**Two cautions:**
- "Big wooden studio room" was chosen over "live room", which could feed the concert problem. If the result comes back sounding like a concert, cut "thunderous" first.
- "Gated-reverb" is strongly tied to 1980s pop. Synths are in Exclude Styles, but if 80s textures creep in, drop that phrase before anything else.

**In Logic:** your drum bus already has parallel compression (Logic Compressor in FET mode, 8:1+). For the bridge fill, add a gated reverb on a send for those few bars only. The Neutron transient shaper can restore attack on kick and snare if the render's hits are soft.

### What changed from v1
- **The style field now describes a real band.** v1 named one instrument ("hypnotic bass"). v2 names the players and how they're recorded: fingered electric bass, a hard-hitting acoustic drum kit, down-tuned guitars through cranked tube amps, room-mic'd drums, open cymbals, natural room ambience, analog tape.
- **The two-instrument rule is broken on purpose.** A grunge power trio is bass, drums and guitar; dropping any one of them invites Suno to fill the gap with something else. Three instruments, each one specific.
- **Live-audience sound and synths are excluded.** Exclude Styles is parsed as its own layer, which makes it the most direct lever. Five exclusions is the cap, so "electronic beats" and "808 bass" made room for the two audience items: the first overlaps with "drum machine", and the fingered electric bass up front already rules out the second.
- **Every word that suggests a concert is gone.** "Live band" and "live drum kit" can read as a live performance, and "stadium-sized" names a venue. They're now a real band "tracked together in the studio", an "acoustic drum kit" and "anthemic". This pairs what you want (studio) with what you don't (audience) in both fields, including "no audience" in the performer declaration.
- **"Human feel slightly behind the beat"** answers the 2.6% grid measurement.
- **Every section tag names who plays.** "Iconic catchy memorable hook riff" asked for a quality, not a sound. It now asks for a solo overdriven guitar riff, with bass and drums entering in turn.
- **`[instrumental solo]` is now a melodic grunge guitar solo.** It restates the chorus vocal melody slowly, the way classic grunge solos do, with long sustained bends, a few stuttering kill-switch cuts, and the rhythm section described so Suno doesn't reach for a synth lead. It's described positively (slow, singable, few notes with lots of space) rather than with "no shredding", because naming the thing you don't want in the lyrics box still puts it in front of the model. If a render still comes back fast and flashy, swap "autotune" in Exclude Styles for "virtuoso shred guitar".
- **The bridge is atmospheric and underwater.** The clean guitar gets a watery chorus shimmer, which is the classic grunge "underwater" guitar sound, plus echo and long reverb, over bass alone until the `[Drum Fill]`. In post, skip RX De-reverb on the bridge guitar, or it will strip out the atmosphere you asked for, and add your own delay and reverb sends (ChromaVerb, Space Designer) if the render is too dry.
- **Performer declaration added** at the top of the lyrics, stating the vocal and band setup in both fields.
- **Lyrics untouched**, apart from removing a double space and straightening curly apostrophes. All three choruses repeat word for word.

---

## Lyrics field
Paste everything below the line.
Style field: 830 characters (limit 1,000) · Exclude: 86 · Lyrics field: 3,646 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Four-piece rock band tracked in the studio: acoustic drums, electric bass, two electric guitars. No synths, no programmed beats, no audience. Solo male lead: dark seductive baritone, raw and unpolished, low croon in the verses, full-throated roar in the choruses. Gang vocals on the shouted ad-libs only.]

[Intro - solo overdriven electric guitar plays the riff, then a sharp flammed snare fill and the full band crashes in hard]
[Instrumental - full band locks into the riff, pounding kick and cracking snare, heavy and stomping]

[Verse 1 - quiet, simple kick and snare locked to the bass, clean guitar, low intimate croon]
You've been waiting for permission
Playing by their dead religion
I see the fire they tried to kill
Baby, down here—you bend the will

[Pre-Chorus - rising, thunderous tom fills building, guitars feeding back]
Forget what you thought you were
This is real, everything else —
[Stop - full band cuts out dead, silence, solo a cappella vocal]
BLUR

[Chorus - loud, full band slams back in hard on the downbeat, pounding drums, crashing cymbals, wall of distorted guitars, roaring vocal]
Hallow
Wallow
Swallow
You're a somebody now! (Ho!)

Hallow
Wallow
Swallow
Queen of the nobodies! (Woah!)

(Aye!) (hey!) (yay!)
You're a somebody now!
(Aye!) (hey!) (yay!)
Queen of the nobodies!

[Instrumental Break - bass riff alone over a lone pounding kick drum, then a tom fill and the band crashes back in]

[Verse 2 - quiet, simple kick and snare locked to the bass, clean guitar, low intimate croon]
You wanted a mirror... (I'll be your reflection)
You wanted a throne... (I'll give you protection)
Light of the lights? Baby, you're the exception
Rule by my side - perfect connection

[Pre-Chorus - rising, thunderous tom fills building, guitars feeding back]
Queen of the chaos, goddess of survival
Forget the pleh-ROW-mah [pleroma] — this is your title!

[Chorus - loud, booming tom fill into the full band, pounding drums, crashing cymbals, wall of distorted guitars, roaring vocal]
Hallow
Wallow
Swallow
You're a somebody now! (Ho!)

Hallow
Wallow
Swallow
Queen of the nobodies! (Woah!)

(Aye!) (hey!) (yay!)
You're a somebody now!
(Aye!) (hey!) (yay!)
Queen of the nobodies!

[Guitar Solo - melodic grunge lead guitar playing a variation of the chorus vocal melody, slow and singable, few notes with lots of space, long sustained bends, raw overdriven tone, a few stuttering on-off kill-switch cuts, pounding drums and bass holding the groove, no vocals]

[Bridge - atmospheric and underwater, bass and clean guitar only, the guitar with a watery chorus shimmer drenched in echo and long reverb, tension building, guitars swelling]
Look at what you've built from nothing
(Hallow, hallow)
See how they all need your light
(Wallow, wallow)

You can't leave now—what would they do?
(Swallow, swallow)
This kingdom only works with you
(Follow, follow)

Don't look up—there's nothing there
(Stay here, stay here)
Just mirrors, mirrors everywhere
No where to hide—but HERE!

[Drum Fill - drums return with a thunderous gated tom fill rolling down the toms, huge and booming]

[Final Chorus - loudest, full band at full force, pounding drums, crashing cymbals, roaring vocal]
Hallow
Wallow
Swallow
You're a somebody now! (Ho!)

Hallow
Wallow
Swallow
Queen of the nobodies! (Woah!)

(Aye!) (hey!) (yay!)
You're a somebody now!
(Aye!) (hey!) (yay!)
Queen of the nobodies!

[Outro - band drops out, hypnotic bass riff and clean guitar with slow lone snare hits on every beat, vocal fading]
You're a somebody now…
Queen of the…
You're a somebody now…
Queen of the…
You're a somebody now…
Queen of the…
Nobodiessszzz…

[Fade out]
[End]
