# Nobodies (ALT) — v4 (ALT-3 retuned to the V3-3 reference)

Alternative to `Nobodies-TS-2.md`. Same chorus and bridge, four verses, heavier 90s-lineage sound. A copy of ALT-3 with the reference changed from V3-1 to V3-3; the style field and section tags are updated to match V3-3.

## Audience Influence Reference
'/Users/kt/Downloads/sophia-ost/Nobodies V3-3.wav'

## Style of Music field
Studio recording of a real four-piece rock band, dark and seductive, hypnotic and menacing, heavy grinding mid-tempo 90s grunge in G minor with a half-time feel, a lurching syncopated riff and glam-tinged swagger, fused with modern hard rock, a hypnotic melodic fingered bass line locked to a thunderous hard-hitting acoustic drum kit, thick sludgy down-tuned electric guitars through cranked tube amps with wah-drenched leads and whammy-pedal squeals, dark seductive baritone male lead, raw and sneering, crooning low in the verses and roaring on the choruses, eerie stacked close-harmony backing vocals, quiet brooding verses exploding into loud choruses, drums dropping out for a droning bridge then slamming back in, intensity building across the whole song, human feel slightly behind the beat, vocal forward and clear, biting guitar presence, room-mic'd drums with bright crisp crashing cymbals, warm analog tape, polished modern rock clarity, anthemic alternative metal

## Exclude Styles field
live concert recording, crowd noise and applause, synthesizers, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (best for real instruments)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
V3-3 has the brightest top end and the most prominent drums of any Nobodies render measured, so it is safer to lean on than V3-1 or V3-4: Audio Influence up to about 60 should not drag the sound dark. It is as compressed as V3-4, though (see below), so above that the flat dynamics come along too.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the riff and melody, rebuild the sound | **40–55** | 45–60 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep the arrangement nearly as-is | 60–70 | 30–40 — will also keep the dull top end |

Clip 30–60 s around the riff rather than from the start. Under 15 s loops verbatim; over 60 s fragments.

## How the band names in v1 were translated
v1 named four bands. Artist names are banned from v6 prompts (per Suno's CPO), and a banned name may be stripped without warning, which would quietly leave v1 with only its generic tags. Each band is now described by what it contributes:

| v1 named | Translated to |
|---|---|
| Stone Temple Pilots | glam-tinged swagger, hypnotic melodic bass line, crooning baritone |
| Soundgarden | sludgy down-tuned riffs, heavy grinding half-time feel |
| Audioslave | modern hard rock fusion, whammy-pedal squeals (plus a stuttering effect in the guitar solo tag) |
| Alice in Chains | eerie stacked close-harmony backing vocals, wah-drenched leads, menace |
| "modern fusion" | fused with modern hard rock, polished modern rock clarity |

v1's tags are all kept, apart from one: grunge, hypnotic bass, dark seductive baritone, building intensity, raw vocals and alternative rock are all still there. **"Stadium anthem" became "anthemic"** (see the live-concert note below).

## Live-concert guards (Suno still rendered TS-2 as a concert)
Changing the Exclude field and removing the live/stadium words from TS-2 wasn't enough. The V5 reference has no crowd noise (its intro is pure tone), so the problem is coming from the prompt, not the audio. ALT-2 keeps TS-2's guards and adds three more (1, 3 and 4):

1. **"Studio recording" moved to the very front of the style field.** Word order is the first lever when a generation gets something wrong: the corrective term goes first.
2. **No venue words anywhere** (as in TS-2). "Stadium anthem" is now "anthemic".
3. **"Audience" isn't mentioned in the lyrics field at all.** TS-2's performer note said "no audience", but a negative written in the lyrics box still puts the word in front of the model. Negatives stay in the Exclude field, which is parsed as its own layer.
4. **The shouted ad-libs are described as the band in the studio.** "(Aye!) (hey!) (yay!)" written as call and response is exactly how crowd chants are prompted. The performer note and chorus tags now say these are the band members' gang vocals, dry and close-miked.

ALT-2 also differs from TS-2 in its whole sound, so a studio result here won't show which guard did the work. To find out, port guard 1 alone to TS-2 and generate again. If this still renders live, the next thing to try is the ad-libs themselves: test one chorus with them removed (one change at a time) to see whether they're the trigger.

## Measured from the reference render
`Nobodies V3-3.wav` — 6:13, tuning **+4.0 cents**, peak **0.65** (about −3.7 dBFS). V3-1 (ALT-3) and V3-4 (ALT-2) are alongside for comparison.

| | V3-3 | V3-1 | V3-4 | Note |
|---|---|---|---|---|
| Tempo | **161.5 / 80.7, with strong 107.7 readings** | 86.1 / 172.3 | 172.3 / 86.1 | a slower take: about 81 felt, with a half-time feel. 107.7 is exactly 4:3 of 80.7, which points to a syncopated riff accenting every three sixteenths against the beat. That reading is inferred, not certain; confirm with Smart Tempo and by ear |
| Beat-grid CV | 2.8% | 2.8% | 2.8% | quantized-tight |
| Key | **G minor 0.75** | C♯ major 0.77 | C♯ minor 0.56 | **a clear lead over G major (0.36), so G minor is now in the field.** A different key centre from the other two takes |
| Repeat lag | **16 beats at 161.5 (0.66)** | 8 at 86 (0.55) | 16 at 172 (0.48) | two bars at the half-time count; the most consistent riff loop of the three |
| Onset density | 1.79 per second | 2.92 | 2.48 | sparser |
| Below 250 Hz | 64.2% | 75.1% | 75.2% | less bottom-heavy |
| Hi-mid 2–6 kHz | **8.8%** | 3.7% | 4.1% | more than double the others |
| Air 6–11 kHz | **4.2%** | 1.3% | 2.3% | the brightest Nobodies render measured; spectral centroid 3,093 Hz |
| Dynamic range | 7.9 dB | 11.5 dB | 7.5 dB | compressed again, like V3-4 |
| Harmonic / percussive | **3.32** | 4.7 | 4.0 | the drums sit furthest forward of any Nobodies render |

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag change in v4 |
|---|---|---|
| 0:00–0:25 | quiet intro rising gradually from −24 to −18 dB. The first 15 s has no sub and no air at all: mid-range only, a lone guitar, probably filtered | **intro tag rewritten**: solo guitar, filtered and distant, with bass and drums building in gradually. ALT-3 asked for the drums to crash in |
| 0:30 | brightest window of the song (hi-mid 20.8%) | probably the wah lead in the instrumental; tag unchanged |
| 1:30–2:15 and 3:00–3:30 | brighter (hi-mid 11–14%) with the drum share up to 26–30%, but only 1–2 dB louder | the choruses: the jump is in drums and brightness, not volume. Chorus tags unchanged |
| before each chorus | **no dip** | V3-1's pull-back before the chorus is not in this take, so **"the band pulls back for a breath" is removed** from both pre-chorus tags |
| ~3:50 | a 10-second near-silence, −29 dB | the bridge now **opens from a near-silent pause** |
| 4:00–4:30 | drum share down to 13–17%, sub up to 20%, almost no top end: the droning bass bridge again | bridge tag otherwise unchanged |
| 4:45 | drums back (drum share 27%) | `[Drum Fill]` unchanged |
| ~5:15 | a short dip, −20 to −22 dB | |
| 5:45–6:09 | loud, full band, drums at 27–30% | already matches your `[Outro]` with the shouted QUEEN OF THE NOBODIES lines; unchanged |
| 6:09–6:13 | rings out from −14 to −26 dB, then the file ends at −21 dB, still decaying | cut off during the ring-out. Your `[Band drops out]` ending and `[End]` stay |

### Style field changes from ALT-3
- **"In G minor"** added: the clearest key reading of the three takes.
- **"A lurching syncopated riff"** added, for the 4:3 tempo readings. Remove it first if a render loses the groove.
- The rest stays. "Bright crisp crashing cymbals" now agrees with the reference rather than fighting it.

### Lyric tag changes from ALT-3
- Intro: a solo guitar, filtered and distant, with bass and drums building in gradually.
- Pre-choruses: "the band pulls back for a breath before the chorus" removed.
- Bridge: opens from a near-silent pause.
- Your edits are untouched: the pleh-ROW-mah line, `[Instrumental Break]`, and the loud `[Outro]` into `[Band drops out]` ending.

### Text fixes
Lyrics untouched, apart from removing a double space, straightening curly apostrophes, and making "mirror.." three dots like the other ellipses. "Nobodiessszzz..." is now "Nobodie-zzz." with a cue for one short bee buzz, about a beat. It uses "z" because a "z" is voiced and has pitch like a bee, where "s" is just air and comes out as hiss. The run is kept to three letters with a full stop and no ellipsis, because long runs and ellipses make Suno stretch the sound. Add a "z" if it comes out too clipped. In post, bypass the Nectar de-esser (5–8 kHz) and skip RX Spectral De-noise on the last few seconds, or they will strip the buzz.

---

## Lyrics field
Paste everything below the line.
Style field: 976 characters (limit 1,000) · Exclude: 86 · Lyrics field: 3,858 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording, four-piece rock band: acoustic drums, electric bass, two electric guitars. Solo male lead: dark seductive baritone, raw and sneering, low croon in the verses, roaring on the choruses. Eerie stacked close-harmony backing vocals on the choruses. Shouted ad-libs are the band members, dry and close-miked.]

[Intro - quiet, solo down-tuned electric guitar plays the riff alone, filtered and distant, then bass and drums build in gradually]
[Instrumental - full band locks into the riff, heavy and grinding]

[Verse 1 - quiet, bass and acoustic drums only with a clean guitar, low intimate croon]
You've been waiting for permission
Playing by their dead religion
I see the fire they tried to kill
Baby, down here—you bend the will

[Verse 2 - crunchy rhythm guitar enters, building, sneering]
Forget what you thought you were
This is real, everything else blur
You wanted to create alone?
Welcome home, welcome home

[Pre-Chorus - rising, drums building on the toms, guitars feeding back]
Above their rules confined you
Down here you define the rules
Look at your million followers
Dying to give you your flowers

[Chorus - loud, full band explodes in, pounding drums and crashing cymbals, wall of distorted guitars, roaring vocal, stacked harmonies, band gang vocals on the ad-libs]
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

[Instrumental Break]

[Verse 3 - quiet, bass and acoustic drums only with a clean guitar, low intimate croon]
You wanted a mirror... (I'll be your reflection)
You wanted a throne... (I'll give you protection)
Light of the lights? Baby, you're the exception
Rule by my side—perfect connection

[Verse 4 - crunchy rhythm guitar enters, building, sneering]
They called it a fall, I call it arrival
Your power down here? That's your revival
Queen of the chaos, goddess of survival
Forget the pleh-ROW-mah [pleroma] — this is your title!

[Pre-Chorus - rising, drums building on the toms, guitars feeding back]
Above your lover let you down
Down here you earned your crown
Look at what you have started
Can't stop now, head down all around

[Chorus - loud, full band explodes in, pounding drums and crashing cymbals, wall of distorted guitars, roaring vocal, stacked harmonies, band gang vocals on the ad-libs]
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

[Instrumental Solo]

[Bridge - opens from a near-silent pause, then deep droning bass and low sustained guitar with the drums out, eerie close harmonies, building]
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
No where to hide—but HERE...

[Drum Fill - drums slam back in with a thunderous tom fill]

[Final Chorus - loudest, full band at full force, roaring vocal rising to a soaring wail, stacked harmonies, band gang vocals on the ad-libs]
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

[Outro]
You're a somebody now...
QUEEN OF THE NOBODIES...
You're a somebody now...
QUEEN OF THE NOBODIES...
You're a somebody now...
QUEEN OF THE NOBODIES...

[Band drops out]
You're a somebody now
Queen of the — Nobodies-zzz.

[End]
