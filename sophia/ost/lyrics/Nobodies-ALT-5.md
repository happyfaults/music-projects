# Nobodies (ALT) — v5 (ALT-3 retuned to the V3-2 reference)

Alternative to `Nobodies-TS-2.md`. Same chorus and bridge, four verses, heavier 90s-lineage sound. A copy of ALT-3 with the reference changed from V3-1 to V3-2; the style field and section tags are updated to match V3-2.

## Audience Influence Reference
'/Users/kt/Downloads/sophia-ost/Nobodies V3-2.wav'

## Style of Music field
Studio recording of a real four-piece rock band, dark and seductive, hypnotic and menacing, heavy grinding mid-tempo 90s grunge in F minor with a half-time feel, a lurching syncopated riff and glam-tinged swagger, fused with modern hard rock, a hypnotic melodic fingered bass line locked to a thunderous hard-hitting acoustic drum kit, thick sludgy down-tuned electric guitars through cranked tube amps with wah-drenched leads and whammy-pedal squeals, dark seductive baritone male lead, raw and sneering, crooning low in the verses and roaring on the choruses, eerie stacked close-harmony backing vocals, quiet brooding verses exploding into loud choruses, dropping to a hushed bridge then slamming back in, intensity building across the whole song, human feel slightly behind the beat, vocal forward and clear, biting guitar presence, room-mic'd drums with bright crisp crashing cymbals, warm analog tape, polished modern rock clarity, anthemic alternative metal

## Exclude Styles field
live concert recording, crowd noise and applause, synthesizers, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (best for real instruments)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
V3-2 has the least air of any Nobodies render measured (1.0% above 6 kHz), so keep Audio Influence at 50 or below, or Suno will copy the dull top end and cancel the bright cymbals in the style field. Its drums sit well forward, which is worth keeping (see below).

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
`Nobodies V3-2.wav` — 4:51, tuning **+4.0 cents**, peak **0.57** (about −4.8 dBFS). The other three takes are alongside for comparison.

| | V3-2 | V3-1 (ALT-3) | V3-3 (ALT-4) | V3-4 (ALT-2) | Note |
|---|---|---|---|---|---|
| Tempo | **83.4, with strong 112.3 readings** | 86.1 / 172.3 | 80.7 / 161.5, 107.7 | 86.1 / 172.3 | about 83 felt, half-time feel. 112.3 sits close to 4:3 of 83.4, the same off-beat riff pattern seen in V3-3; inferred, not certain |
| Beat-grid CV | 2.5% | 2.8% | 2.8% | 2.8% | the tightest grid of the four |
| Key | **F minor 0.72** | C♯ major 0.77 | G minor 0.75 | C♯ minor 0.56 | **a clear lead over F major (0.47), so F minor is now in the field.** Every take lands in a different key |
| Repeat lag | 8 beats (0.57) | 8 (0.55) | 16 at 161.5 (0.66) | 16 at 172 (0.48) | the same two-bar riff |
| Onset density | 2.31 per second | 2.92 | 1.79 | 2.48 | |
| Below 250 Hz | 69.4% | 75.1% | 64.2% | 75.2% | |
| Hi-mid 2–6 kHz | 5.8% | 3.7% | 8.8% | 4.1% | |
| Air 6–11 kHz | **1.0%** | 1.3% | 4.2% | 2.3% | **the least air of any render measured**; spectral centroid 2,391 Hz, also the lowest |
| Dynamic range | 9.0 dB | 11.5 dB | 7.9 dB | 7.5 dB | |
| Harmonic / percussive | **3.40** | 4.7 | 3.32 | 4.0 | drums well forward, close to V3-3 |

### Section map
Estimated from loudness, the drum share of each 15-second window, and the spectrum. Times are approximate.

| Time | What the audio does | Tag change in v5 |
|---|---|---|
| 0:00–0:12 | very quiet (−34.7 dB in the first five seconds), mid-range only: no bass, no cymbals. A lone guitar, probably filtered | **intro tag rewritten**: very quiet solo guitar, filtered and distant, no bass until the band crashes in |
| ~0:12 | the band crashes in, drum share jumps to 30–32% | |
| 0:15–1:05 | drum- and bass-heavy verses, dark (hi-mid ~2%) | verse tags unchanged |
| ~1:10 and ~2:25 | a five-second dip (−19.7, −19.0 dB) right before the choruses | V3-1's pull-back is back, so "the band pulls back for a breath" **stays** in both pre-chorus tags |
| 1:15–1:45 and 2:30–2:50 | brighter (hi-mid 8–9%), slightly louder | the choruses; tags unchanged |
| ~2:55 | a dip, −21.7 dB | |
| 3:00–3:25 | loud, bright, drum share falling to 15% | probably the guitar solo; tag unchanged |
| 3:30–4:05 | **quiet (−20 dB), drums at 10%, almost no bass (sub 6%) and no top end** | **bridge tag rewritten**: hushed and thin rather than V3-1's loud bass drone |
| ~4:00 | drums return alone (drum share 23%) while the bass is still out | **drum fill rewritten**: drums come back alone and build, then slam into the final chorus |
| 4:15–4:48 | loudest section, −14.1 dB | final chorus unchanged |
| 4:48–4:50 | loud to silence in about a second and a half (−18.6 → −32 → −57 dB) | a quick, clean stop. Your `[Outro]` into `[Band drops out]` ending and `[End]` stay |

### Style field changes from ALT-3
- **"In F minor"** added: a clear key reading.
- **"A lurching syncopated riff"** added, for the 4:3 tempo readings (as in ALT-4). Remove it first if a render loses the groove.
- **"Dropping to a hushed bridge then slamming back in"** replaces "drums dropping out for a droning bridge": V3-2's bridge is quiet and thin, not a bass drone.
- "Bright crisp crashing cymbals" stays, and matters more here than in any other take.

### Lyric tag changes from ALT-3
- Intro: very quiet, solo guitar alone, filtered and distant, then the band crashes in. No bass in the intro.
- Bridge: hushed, the drums and bass pulled right back, low sustained guitar, eerie close harmonies.
- Drum fill: the drums come back in alone and build, then a thunderous tom fill slams into the final chorus.
- Your edits are untouched: the pleh-ROW-mah line, `[Instrumental Break]`, and the loud `[Outro]` into `[Band drops out]` ending.

### Text fixes
Lyrics untouched, apart from removing a double space, straightening curly apostrophes, and making "mirror.." three dots like the other ellipses. "Nobodiessszzz..." is now "Nobodie-zzz." with a cue for one short bee buzz, about a beat. It uses "z" because a "z" is voiced and has pitch like a bee, where "s" is just air and comes out as hiss. The run is kept to three letters with a full stop and no ellipsis, because long runs and ellipses make Suno stretch the sound. Add a "z" if it comes out too clipped. In post, bypass the Nectar de-esser (5–8 kHz) and skip RX Spectral De-noise on the last few seconds, or they will strip the buzz.

---

## Lyrics field
Paste everything below the line.
Style field: 964 characters (limit 1,000) · Exclude: 86 · Lyrics field: 3,967 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording, four-piece rock band: acoustic drums, electric bass, two electric guitars. Solo male lead: dark seductive baritone, raw and sneering, low croon in the verses, roaring on the choruses. Eerie stacked close-harmony backing vocals on the choruses. Shouted ad-libs are the band members, dry and close-miked.]

[Intro - very quiet, solo down-tuned electric guitar plays the riff alone, filtered and distant, then the full band crashes in]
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

[Instrumental Solo]

[Bridge - hushed, drums and bass pulled right back, low sustained guitar, eerie close harmonies, building]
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

[Drum Fill - drums come back in alone and build, then a thunderous tom fill slams into the final chorus]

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
