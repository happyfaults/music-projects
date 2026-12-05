# Hide and Seek — v2 (studio soul band, raw female rap, intro matched to the reference)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Hide and Seek (5.5) 1-2.wav` (a v5.5 render)

**Cut short:** this generation never reached the final chorus or the outro. Its last 23 seconds are the warbling intro vocal coming back, and then the file stops mid-phrase (see below). You're regenerating for a full track, so use this render for the intro, the groove and the sound, not for the ending.

## Style of Music field
Studio recording, confident and uplifting, introspective yet empowering, mid-tempo boom-bap conscious hip hop with a head-nodding swing, a soul band tracked together in the studio, hard-hitting acoustic drums with a crisp snare, a deep round bass guitar, warm Rhodes and soul guitar licks, a real horn section with subtle swells in the verses and triumphant brass stabs on the choruses, confident lyrical female rapper with a warm soulful delivery, dense internal rhymes and precise wordplay, raw and close-miked, sung soulful hooks with layered harmonies, call-and-response gang-vocal chants recorded in the studio, a bright wordless female vocal in the intro, warbling like a phone alarm, punchy drums, deep controlled low end, vocals crisp and upfront, wide stereo horns, alternative hip hop

## Exclude Styles field
live concert recording, crowd noise and applause, 808 bass, drum machine, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**Max Mode toggle: on.** The v6 FAQ lists it for longer tracks. Three verses of dense rap, a post-chorus, a bridge and a final chorus need about 4:30–5:00 at this tempo, and the reference ran out at 3:53. This is the documented setting for exactly that.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With the reference (to match the intro)**
Clip **0:00–0:50**: the warbling vocal intro, the bass swell, the beat drop at about 0:28, and the start of verse 1. That gives Suno the intro you want to match, plus the groove.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Match the intro and groove, rebuild with a studio band | **45–55** | 45–55 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep it nearly as-is | 60+ | will keep the 808-style sub; not recommended |

## Measured from the reference render
`Hide and Seek (5.5) 1-2.wav` — 3:53 (cut off), tuning **0.0 cents**, peak **0.52** (about −5.6 dBFS)

| | Measured | Note |
|---|---|---|
| Tempo | **86.1 BPM**, steady from 0:15 to 3:15 | no drift. Boom-bap's home tempo, so "mid-tempo boom-bap with a head-nodding swing"; no number |
| Beat-grid CV | 3.2% | |
| Key | A major 0.66, A minor 0.63, D major 0.62 | **ambiguous, so no key in the field** |
| Repeat lag | 8 and 16 beats (0.36 each) | two- and four-bar loops |
| Harmonic / percussive | **2.44** | drums well forward, as hip hop should be |
| Sub 20–60 Hz | **35.4%**, up to 53% in the loudest stretch | a heavy 808-style sub. The field asks for "a deep round bass guitar" and "deep controlled low end"; 808 bass is in Exclude Styles |
| Hi-mid 2–6 kHz | 7.9% | rap consonants have room |
| Air 6–11 kHz | 2.0% | |
| Dynamic range | 13.3 dB | |

### The intro, measured second by second
This is what the intro tag now describes.

| Time | What the audio does |
|---|---|
| 0:00–0:08 | **a bright, strong female wordless "ahhh"** alone, held high between about 880 and 1,320 Hz (roughly A5 up to E6). A vocal effect adds a fast warble, about 10 times a second, that makes it ring like a phone alarm. No bass, almost no percussion. You identified it by ear; the numbers alone suggested a ringtone |
| 0:08–0:10 | **near silence**, −33 dB |
| 0:11–0:23 | the warbling voice returns, quieter, under the spoken vocal, with light percussion |
| 0:24–0:26 | **a deep bass note swells** at about 110 Hz (A2) |
| ~0:28 | **the beat drops**: sub jumps to 38%, drums to 29%, level to −16 dB |

**The new intro tags:**
```
[Intro - a bright strong female voice holds a high wordless ahhh with a fast warbling tremolo, like a phone alarm ringing, then a breath of silence]
Ahhhh... ahhhh...
[The warbling voice returns softly under a half-spoken, sleepy vocal]
Yeah... wake up...
Hide and seek... with the infinite me...
[A deep bass note swells, then the full band beat drops]
```
v1's bare `[Intro]` relied on the style field's "phone ringing and alarm clock sound effects in intro". The reference has no sound effect at all. It's a Suno vocal trick: a bright female "ahhh" processed with a warble so it *sounds* like a phone alarm. So the tags name **the voice first and the alarm only as a comparison**. Suno weights earlier words more, so it should render a singer with an effect, not a literal ringtone. A ringtone would also clash with "synthesizers" in Exclude Styles. "Ahhhh... ahhhh..." is written as a lyric line, so Suno sings it; it's not in parentheses, which would make it a background ad-lib. The style field matches: "a bright wordless female vocal in the intro, warbling like a phone alarm", with no quotation marks, since quoted words in the style field can get sung. **If the warble doesn't appear,** add "processed, ringing" before "tremolo" in the intro tag and change nothing else.

### The rest of the reference

| Time | What the audio does |
|---|---|
| 0:28–3:15 | the verses, pre-choruses, choruses and post-chorus at a steady −14.4 to −17 dB. Loudest at ~2:30 (sub 53%), probably chorus 2 |
| 3:00–3:30 | the drum share falls to about 22%: probably the half-time bridge |
| **3:30–3:53** | **the warbling vocal returns** (the same notes, 880–1,320 Hz), a near-silence at 3:37–3:41, the voice again, and **the file stops mid-phrase** with no fade |

So the cut-short render ended by bringing the warbling voice back instead of reaching the final chorus. **Optional idea:** if you like it as a bookend, add `[The warbling ahhh voice returns, ringing like a phone alarm, and cuts off]` between "I AM..." and `[End]`. It isn't in the lyrics field yet, so the full-length render ends on your outro first.

### Live-audience fix (Suno rendered a live band and crowd)
"Live soul band" was my mistake: on Nobodies the word "live" already pulled renders toward a concert. Fixed in four places:
1. **Style field:** opens with **"Studio recording"**. Word order is the first lever when a generation gets something wrong, so the fix goes first. "A live soul band" became **"a soul band tracked together in the studio"**.
2. **Performer note:** opens with "Studio recording", and "Live soul band" became "Soul band in the studio".
3. **Exclude Styles:** now **live concert recording, crowd noise and applause**, 808 bass, drum machine, autotune. With five as the cap, two items made room: "trap hi-hats" (drum machine and the boom-bap description already rule it out) and "synthesizers" (the style field names only acoustic instruments). If synths creep in, swap "autotune" out for "synthesizers".
4. **No audience word** anywhere in the lyrics box. The choruses and post-chorus already say "gang-vocal chant in the studio" and "the crew answers".

**If it still renders live:** the call-and-response post-chorus "(heee!) (peak!) (hero!)" is shaped exactly like crowd participation. Test one render with that section's tag changed to "the rapper's own voice doubled answering herself", one change at a time. Also check the reference: if you're using the 0:00–0:50 clip, listen for crowd sounds in it, because Audio Influence would carry them over.

### What changed from v1
- **The style field is rebuilt from scratch.**
  - Removed: "is max mode max max quality max max real instruments max max dynamic vocal style mix studio master". The playbook found that typing MAX MODE into the style field does nothing; the real lever is the app toggle. Repeated quality words also use up the most heavily weighted part of the field.
  - Replaced with fragments describing the sound: mood first, then the groove, then a soul band tracked in the studio (hard-hitting acoustic drums, a deep round bass guitar, Rhodes, soul guitar, a real horn section), then the rapper, then the mix.
- **"Soul samples" became "a soul band tracked together in the studio".** Real instruments that sound like the records people sample.
- **The horn moments are kept and placed:** subtle swells in the verses, triumphant brass stabs on the choruses, a full horn section on chorus 2 and the final chorus.
- **The artist's name is out of all three verse tags.** Artist names are banned from v6 prompts, and a name in a tag may be stripped or rejected. Each tag now describes the flow instead: "dense lyrical depth", "precise intricate wordplay", "poetic storytelling flow".
- **"Crowd chant" became "gang-vocal chant in the studio"** in both choruses. On Nobodies, crowd and stadium words produced a live-concert sound. The crew shouts the post-chorus answers instead.
- **Dropped:** "viral TikTok chant, super catchy" (hype, not sound). The post-chorus is described by what it does: the lead calls, the crew answers in parentheses.
- **Raw vocal:** "raw and close-miked", with a performer note at the top of the lyrics. Autotune is in Exclude Styles.
- **Exclude Styles:** live concert recording, crowd noise and applause, 808 bass, drum machine, autotune. See the live-audience fix above.
- **Verse 3 and the bridge pull back**, matching the reference's lower drum share around 3:00–3:30, so the final chorus has room to explode.
- **`[End]` added** after "I AM...".
- **Lyrics untouched**, apart from trimming trailing spaces and straightening curly apostrophes.

---

## Lyrics field
Paste everything below the line.
Style field: 794 characters (limit 1,000) · Exclude: 82 · Lyrics field: 4,783 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording. Female conscious rapper, raw and close-miked, sung soulful hooks. Soul band in the studio: drums, bass guitar, Rhodes, guitar, horn section.]

[Intro - a bright strong female voice holds a high wordless ahhh with a fast warbling tremolo, like a phone alarm ringing, then a breath of silence]
Ahhhh... ahhhh...
[The warbling voice returns softly under a half-spoken, sleepy vocal]
Yeah... wake up...
Hide and seek... with the infinite me...
[A deep bass note swells, then the full band beat drops]

[Verse 1 - conscious rap flow, dense lyrical depth, introspective yet sharp, drums, bass and Rhodes, subtle horn swells]
The voice from the higher timeline whispered soft and clear
"Imagination's your power — that's the God right here"
Assume the end you want, feel it deep inside
The world reshapes itself to match the vibe you ride
Everyone around you plays the role you cast
Mirror of your inner script — future, present, past
Revise the scene if it don't feel right
Change the state within — watch the outer world ignite

[Pre-Chorus - sung melodic rise, layered harmonies building, horns swelling]
We playin' hide and seek...
The self hidin' from itself just to feel the peak...

[Chorus - anthemic sung hook, rising energy, triumphant brass stabs, gang-vocal chant in the studio]
Hide and seek — imagination lights the spark
Passion guides the way through the dark
Synchronicity starts to flow
Signs and wonders begin to show
Hide and seek — feel the wish come alive
Imagination and passion collide
Synchronicity opens the door
The dream you imagined is yours evermore
Hide and seek... hide and seek...
Wake up where past, future, now meet

[Verse 2 - faster flow, conscious bars, precise intricate wordplay, the band locked tight]
WiFi signals tapped to new feed from a parallel life
Passion is the compass — that kick's your frequency in overdrive
Circumstances fade when your state is aligned
Imagination tunes the timeline you will find
All is well right now, no need to force or fight
Joy lights up the path, synchronicities ignite
Reality's a buffet of infinite choice
Pick the dish that excites — raise your inner voice

[Pre-Chorus - building energy, horns rising]
We playin' hide and seek...
The dreamer lost in the dream for the thrill of the peek...

[Chorus - bigger drop, full horn section, gang-vocal chant in the studio]
Hide and seek — imagination lights the spark
Passion guides the way through the dark
Synchronicity starts to flow
Signs and wonders begin to show
Hide and seek — feel the wish come alive
Imagination and passion collide
Synchronicity opens the door
The dream you imagined is yours evermore

[Post-Chorus - catchy call-and-response chant, the lead calls and the crew answers in parentheses, brass stabs]
Hide and seek — with the infinite me! (heee!)
Playin' meek and weak — to reach a new peak! (peak!)
Hide and seek — with the infinite me! (heee!)
Villain and hero — to win game from zero! (hero!)
Hide and seek — with the infinite me! (heee!)
Lover and cheater — to feel love sweeter! (sweeter!)
Hide and seek — with the infinite me!
Wake up a new me — who is thee? (who who?)

[Verse 3 - reflective, poetic storytelling flow, the band pulled back to bass, drums and Rhodes]
The Karen from next door, crystals in her yard
Essential oils burnin', tarot deck on guard
She went down the rabbit hole, eyes wide with the spark
Talkin' 'bout dimensions while we barbecue in the dark
Say life is cosmic drama — God playin' hide and seek
Imagine endless bliss, then add the twist of night
So the wake-up moment feels like pure delight
You scrolled this whole feed just to forget the source
Woke up in the story for the thrill of the course
No lack in the spirit when imagination runs free
Play the game with wonder — that's eternity

[Bridge - half-time, spoken-sung, intimate delivery, sparse Rhodes and soft horns]
Try to imagine never wakin' up again...
Now imagine never havin' gone to sleep...
That's the endless scroll — the self in hide and seek

[Final Chorus - full explosion, layered vocals, triumphant full horn section, the whole band]
Hide and seek — imagination lights the spark
Passion guides the way through the dark
Synchronicity starts to flow
Signs and wonders begin to show
Hide and seek — feel the wish come alive
Imagination and passion collide
Synchronicity opens the door
The dream you imagined is yours evermore
Hide and seek... hide and seek...
Wake up where past, future, now meet
(We are the dreamer... and the dream)

[Outro - fading beat, echoing chant, horns trailing off]
Hide and seek... meek to peak... (peak!)
Hide and seek... zero to hero... (hero!)
Hide and seek... cheater to lover.. (lover!)
Hide and seek... wake up to new me... (new me!)
Hide and seek... who AM I?! (who who?)
I AM...

[End]
