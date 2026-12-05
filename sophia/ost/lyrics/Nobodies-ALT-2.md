# Nobodies (ALT) — v2 (90s grunge lineage, described not name-dropped)

Alternative to `Nobodies-TS-2.md`. Same chorus and bridge, four verses, heavier 90s-lineage sound.

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Nobodies V3-4.wav`

## Style of Music field
Studio recording of a real four-piece rock band, dark and seductive, hypnotic and menacing, heavy grinding mid-tempo 90s grunge with a half-time feel and glam-tinged swagger, fused with modern hard rock, a hypnotic melodic fingered bass line locked to a hard-hitting acoustic drum kit, thick sludgy down-tuned electric guitars through cranked tube amps with wah-drenched leads and whammy-pedal squeals, dark seductive baritone male lead, raw and sneering, crooning low in the verses and roaring on the choruses, eerie stacked close-harmony backing vocals, quiet brooding verses exploding into loud choruses, intensity building across the whole song, human feel slightly behind the beat, vocal forward and clear, biting guitar presence, room-mic'd drums with open crashing cymbals, warm analog tape, polished modern rock clarity, anthemic alternative metal

## Exclude Styles field
live concert recording, crowd noise and applause, synthesizers, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (best for real instruments)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
V3-4 is the darkest and most compressed Nobodies render measured (see below). At high Audio Influence, Suno will copy the muddy top end.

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
`Nobodies V3-4.wav` — 5:01, tuning **+4.0 cents**, peak **0.69** (about −3.2 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **172.3 / 86.1 BPM** | most windows read 172.3; 0:15 and 2:30 read half that. Almost certainly **86 BPM felt, with a double-time grid**, so "heavy grinding mid-tempo with a half-time feel". Confirm with Smart Tempo |
| Beat-grid CV | 2.8% | quantized-tight, hence "human feel slightly behind the beat" |
| Key | **ambiguous** — C♯ minor 0.56, B major 0.50, F♯ major 0.49 | no clear lead, so **no key in the field**. (TS V5 measured clearly as E♭ minor; this render is a different take) |
| Repeat lag | 16 beats (0.48), 32 close behind | a two-bar riff at the half-time count |
| Onset density | 2.48 per second | |
| Bass + sub below 250 Hz | **75.2%** (58.3 + 16.9) | heavier low end than TS V5 (57.6%) |
| Hi-mid 2–6 kHz | **4.1%** | **the fidelity problem** — vocal presence and guitar bite live here. Same reading as the muffled Give It, Shake It render |
| Air 6–11 kHz | 2.3% | no cymbal shimmer |
| Dynamic range | **7.5 dB** | the most compressed render measured so far (TS V5 8.1, Syncy-Linky 11.7) |
| Harmonic / percussive | 4.0 | sustained guitar and bass dominate |

### What's working: the build
Loudness rises steadily across the track: about −18 dB in the first verses, −15.6 by the middle, and **−12.8 dB for the final chorus at 4:15–4:45**. The dip to −21.9 around 3:35 is the bridge. "Building intensity" landed, so it stays, reworded as "intensity building across the whole song".

What's missing is contrast *between* verse and chorus: within each half, the sections play at about the same level. The same quiet-loud fix as TS-2 applies: verse 1 is stripped to bass, drums and a clean guitar; verse 2 brings in crunch; the chorus brings the full wall.

### What's working: the ending
A clean fade: −15.6 → −26.9 → −32.4 dB, then silence at 5:00.4. No cut, no spike. `[End]` closes it. `[Fade out]` was dropped so the fade doesn't swallow the closing buzz.

### Text fixes
Lyrics untouched, apart from removing a double space, straightening curly apostrophes, and making "mirror.." three dots like the other ellipses. "Nobodiessszzz..." is now "Nobodie-zzz." with a cue for one short bee buzz, about a beat. It uses "z" because a "z" is voiced and has pitch like a bee, where "s" is just air and comes out as hiss. The run is kept to three letters with a full stop and no ellipsis, because long runs and ellipses make Suno stretch the sound. Add a "z" if it comes out too clipped. In post, bypass the Nectar de-esser (5–8 kHz) and skip RX Spectral De-noise on the last few seconds, or they will strip the buzz.

---

## Lyrics field
Paste everything below the line.
Style field: 855 characters (limit 1,000) · Exclude: 86 · Lyrics field: 3,758 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording, four-piece rock band: acoustic drums, electric bass, two electric guitars. Solo male lead: dark seductive baritone, raw and sneering, low croon in the verses, roaring on the choruses. Eerie stacked close-harmony backing vocals on the choruses. Shouted ad-libs are the band members, dry and close-miked.]

[Intro - solo down-tuned electric guitar plays the riff, wah-tinged, hypnotic bass joins, then acoustic drums crash in]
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

[Chorus - loud, full band explodes in, wall of distorted guitars, roaring vocal, stacked harmonies, band gang vocals on the ad-libs]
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

[Instrumental Break - bass riff alone, then the band crashes back in]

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

[Chorus - loud, full band explodes in, wall of distorted guitars, roaring vocal, stacked harmonies, band gang vocals on the ad-libs]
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

[Bridge - stripped back to bass and drums, eerie close harmonies, building, guitars swelling back in]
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
(No where, no where)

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

[Outro - band drops out, hypnotic bass riff and clean guitar alone, vocal fading to a hissed whisper]
You're a somebody now...
Queen of the...
You're a somebody now...
Queen of the...
You're a somebody now...
Queen of the...

[Hissed whisper, band drops out, ending on one short bee buzz]
Nobodies-zzz.

[End]
