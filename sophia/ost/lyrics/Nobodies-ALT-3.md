# Nobodies (ALT) — v3 (ALT-2 retuned to the V3-1 reference)

Alternative to `Nobodies-TS-2.md`. Same chorus and bridge, four verses, heavier 90s-lineage sound. A copy of ALT-2 with the reference changed from V3-4 to V3-1; the style field and section tags are updated to match V3-1.

## Audience Influence Reference
'/Users/kt/Downloads/sophia-ost/Nobodies V3-1.wav'

## Style of Music field
Studio recording of a real four-piece rock band, dark and seductive, hypnotic and menacing, heavy grinding mid-tempo 90s grunge with a half-time feel and glam-tinged swagger, fused with modern hard rock, a hypnotic melodic fingered bass line locked to a thunderous hard-hitting acoustic drum kit, thick sludgy down-tuned electric guitars through cranked tube amps with wah-drenched leads and whammy-pedal squeals, dark seductive baritone male lead, raw and sneering, crooning low in the verses and roaring on the choruses, eerie stacked close-harmony backing vocals, quiet brooding verses exploding into loud choruses, drums dropping out for a droning bridge then slamming back in, intensity building across the whole song, human feel slightly behind the beat, vocal forward and clear, biting guitar presence, room-mic'd drums with bright crisp crashing cymbals, warm analog tape, polished modern rock clarity, anthemic alternative metal

## Exclude Styles field
live concert recording, crowd noise and applause, synthesizers, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (best for real instruments)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
V3-1 has the darkest top end of any Nobodies render measured, but it is far less compressed than V3-4, so it is the better reference for dynamics (see below). At high Audio Influence, Suno will copy the dull top end.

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
`Nobodies V3-1.wav` — 4:45, tuning **+3.0 cents**, peak **0.67** (about −3.5 dBFS). V3-4, the ALT-2 reference, is alongside for comparison.

| | V3-1 | V3-4 | Note |
|---|---|---|---|
| Tempo | **86.1 / 172.3 BPM** | 172.3 / 86.1 | the same grid. The tempogram trades the lead between 86 and 172 from window to window, with a weaker reading at 117.5. Still "heavy grinding mid-tempo with a half-time feel"; confirm with Smart Tempo |
| Beat-grid CV | 2.8% | 2.8% | quantized-tight, so "human feel slightly behind the beat" stays |
| Key | C♯ major 0.77, C♯ minor 0.63 | C♯ minor 0.56, B major 0.50 | both centre on C♯. V3-1 leans major, likely power chords with no clear third. **No key in the field**: "minor" would fight the reference and "major" would fight the mood |
| Repeat lag | 8 beats at 86 (0.55) | 16 beats at 172 (0.48) | the same two-bar riff, held more consistently in V3-1 |
| Onset density | 2.92 per second | 2.48 per second | busier |
| Below 250 Hz | 75.1% | 75.2% | the same low-end weight |
| Hi-mid 2–6 kHz | 3.7% | 4.1% | |
| Air 6–11 kHz | **1.3%** | 2.3% | **the darkest top end of any render measured.** The spectral centroid, 2,457 Hz, is the lowest too |
| Dynamic range | **11.5 dB** | 7.5 dB | far less compressed, so V3-1 is the better dynamics reference |
| Harmonic / percussive | 4.7 | 4.0 | the drums sit even further back than in V3-4 |

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag change in v3 |
|---|---|---|
| 0:00–0:10 | quiet intro, −24.5 dB | intro tag now starts "quiet" |
| 0:10 | band crashes in, about −15 dB | unchanged |
| ~1:10 and ~2:15 | a five-second dip (−20.9, −22.7 dB) right before the drums jump to their highest share (31–32%) | pre-chorus tags now pull back for a breath before the chorus slams in |
| ~2:30 | brightest window (hi-mid 9.6%) | probably the solo; tag unchanged |
| ~2:50 | deepest dip, −26.3 dB | |
| 3:00–3:30 | loud (−14.5 dB) but almost no drums (drum share 9.5%), sub 20–26%, almost no top end: a droning bass section | **bridge tag rewritten**: drums drop out, deep droning bass. ALT-2 asked for "bass and drums", which contradicts this reference |
| 3:30 | drums slam back (drum share 30.7%) | **new `[Drum Fill]` section** before the final chorus |
| 3:45–4:20 | loudest, −12.7 dB | final chorus unchanged |
| 4:42 | held at −23.5 dB, then cut to silence within a quarter of a second | a hard stop, which suits the one-beat bee buzz and `[End]` |

The build still works: about −17 dB early on, −12.7 dB at the final chorus. "Intensity building across the whole song" stays.

### Style field changes from ALT-2
- **"Thunderous hard-hitting acoustic drum kit"**, because the drums sit even further back in V3-1 than in V3-4.
- **"Drums dropping out for a droning bridge then slamming back in"**, so the bridge V3-1 actually has is stated in both fields.
- **"Bright crisp crashing cymbals"** instead of "open crashing cymbals", as a counter to the 1.3% air reading. Keep Audio Influence at 55 or below, or the reference will pull the top end back down.

### Lyric tag changes from ALT-2
- Intro starts "quiet".
- Both pre-choruses end with "the band pulls back for a breath before the chorus".
- Both choruses add "pounding drums and crashing cymbals".
- Bridge: drums drop out, deep droning bass and low sustained guitar, eerie close harmonies, building.
- New `[Drum Fill - drums slam back in with a thunderous tom fill]` before the final chorus.
- Your own edits (the pleh-ROW-mah line and the short bee-buzz ending) are untouched.

### Text fixes
Lyrics untouched, apart from removing a double space, straightening curly apostrophes, and making "mirror.." three dots like the other ellipses. "Nobodiessszzz..." is now "Nobodie-zzz." with a cue for one short bee buzz, about a beat. It uses "z" because a "z" is voiced and has pitch like a bee, where "s" is just air and comes out as hiss. The run is kept to three letters with a full stop and no ellipsis, because long runs and ellipses make Suno stretch the sound. Add a "z" if it comes out too clipped. In post, bypass the Nectar de-esser (5–8 kHz) and skip RX Spectral De-noise on the last few seconds, or they will strip the buzz.

---

## Lyrics field
Paste everything below the line.
Style field: 937 characters (limit 1,000) · Exclude: 86 · Lyrics field: 4,034 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording, four-piece rock band: acoustic drums, electric bass, two electric guitars. Solo male lead: dark seductive baritone, raw and sneering, low croon in the verses, roaring on the choruses. Eerie stacked close-harmony backing vocals on the choruses. Shouted ad-libs are the band members, dry and close-miked.]

[Intro - quiet, solo down-tuned electric guitar plays the riff, wah-tinged, hypnotic bass joins, then acoustic drums crash in]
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

[Pre-Chorus - rising, drums building on the toms, guitars feeding back, the band pulls back for a breath before the chorus]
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

[Pre-Chorus - rising, drums building on the toms, guitars feeding back, the band pulls back for a breath before the chorus]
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

[Guitar Solo - wah-drenched lead guitar with whammy-pedal squeals and stuttering on-off cuts, bass and acoustic drums holding the groove, no vocals]

[Bridge - drums drop out, deep droning bass and low sustained guitar, eerie close harmonies, building]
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
