# Hide and Seek — v5 (V6-3-12 reference, real instruments, raw vocals, guitar hook)

## Update: the guitar leads, the horns are rhythm
Suno gave the horns and brass the spotlight and pushed the guitar back. The fix spells out who leads and who supports, in both fields.

- **Style field, word order:** the guitar now comes right after the genre: **"a memorable catchy lead guitar hook front and center carrying the melody through every section"**. That's ahead of the drums, bass and horns. Earlier words carry more weight, and in v5 the horns came before the guitar's role was clear.
- **Style field, horns given a role:** "**horns and brass as rhythm only behind the guitar:** soul samples, subtle horn swells and brass stabs in the choruses and builds, triumphant horn stabs punctuating the anthemic choruses". Your horn wording is kept, but now framed as support. "Triumphant horns" became "triumphant horn stabs": stabs are rhythmic, while "triumphant horns" alone invites a horn melody.
- **Style field, mix:** "lead guitar loud and upfront" sits next to "vocals crisp and upfront".
- **Every section tag names the guitar as the lead and the horns as support:**

  | Section | Tag wording |
  |---|---|
  | Verse 1 | "the lead guitar hook carries the melody" |
  | Pre-choruses | "the guitar hook rising, soft horn swells / horns underneath" |
  | Choruses | "the lead guitar hook loud and front / front and center, horn stabs as rhythm behind it" |
  | Verse 2 | "the lead guitar hook answering the rap" |
  | Post-chorus | "the guitar hook riffing, brass stabs on the beat" |
  | Final chorus | "the lead guitar hook soaring on top, triumphant horn stabs underneath" |
  | Outro | "the horns drop out first, the lead guitar hook last to fade" |
- **Performer note:** "The lead guitar hook carries the melody; drums, bass, horns and piano support it."
- **Exclude Styles:** "808 bass" became **"trumpet solo"**, to stop a horn from taking the melody. Swapping out 808 is low risk here, because V6-3-12 has the lightest sub of all the takes. If the low end turns boomy, put "808 bass" back in place of "trumpet solo".

**If the horns still win:** move "horns and brass as rhythm only behind the guitar" even closer to the guitar phrase, or cut "triumphant horn stabs punctuating the anthemic choruses". Change one thing per render. **In Logic,** the guitar and horns usually land on separate stems, so you can ride the guitar stem up a few dB in the choruses.

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Hide and Seek (5.5) V6-3-12.wav`

The healthiest Hide and Seek render so far: balanced low end, steady tempo, human feel. The one thing to check is the ending (see the section map).

## Style of Music field
Studio recording, confident and uplifting, introspective yet empowering, mid-tempo conscious hip hop with a head-nodding groove, a memorable catchy lead guitar hook front and center carrying the melody through every section, a real drum kit recorded in the studio with a tight punchy kick and crisp snare, a warm round bass guitar, horns and brass as rhythm only behind the guitar: soul samples, subtle horn swells and brass stabs in the choruses and builds, triumphant horn stabs punctuating the anthemic choruses, piano on the quiet bridge, confident lyrical female rapper with a warm soulful delivery, dense internal rhymes and intricate wordplay, raw and close-miked, dynamic vocal delivery, sung hooks with layered harmonies, call-and-response chants recorded in the studio, clean punchy mix, lead guitar loud and upfront, vocals crisp and upfront, wide stereo, alternative hip hop

## Exclude Styles field
live concert recording, crowd noise and applause, drum machine, trumpet solo, autotune

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**Max Mode toggle: on** (the app switch, not the bracket text). The song needs about 4:30–5:00, and this render ends with a sharp cut at 4:26.

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With the reference**
Clip **0:00–0:45**: the whole 23-second intro, the drums dropping in, and the start of verse 1. Unlike 3-1, this reference has no sub-bass problem, so it can carry more weight.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the groove and guitar hook, rebuild cleanly | **50–60** | 40–50 |
| Reference as a loose starting point | 30–40 | 60–70 |
| Keep it nearly as-is | 65+ | will also keep its sharp ending |

## Measured from the reference render
`Hide and Seek (5.5) V6-3-12.wav` — 4:27, tuning **+5.0 cents**, peak **0.62** (about −4.2 dBFS)

| | V6-3-12 | 3-1 (v4) | 2-1 (v3) | Note |
|---|---|---|---|---|
| Tempo | **86–89 BPM**, steady | 89.1 | 86.1 | no drift |
| Beat-grid CV | **5.0%** | 3.9% | 4.0% | the loosest, most human grid of the Hide and Seek takes. That suits real drums |
| Key | C♯ minor 0.66 vs C♯ major 0.64 | E♭ tie | C minor | **a tie, so no key in the field** |
| Sub 20–60 Hz | **14.4%** | 54.3% | 25.9% | **the lightest sub of all Hide and Seek renders.** No 808 problem, so "808 bass" goes back into Exclude Styles to keep it that way |
| Bass 60–250 Hz | 42.0% | 15.1% | 31.2% | the low end is a bass instrument, not sub |
| Mid 500–2000 Hz | 24.1% | 16.1% | 24.5% | room for voice, guitar and horns |
| Hi-mid 2–6 kHz | 7.6% | 6.3% | 7.5% | |
| Air 6–11 kHz | 2.0% | 1.6% | 1.8% | |
| Dynamic range | 12.2 dB | 19.3 dB | 14.0 dB | |
| Harmonic / percussive | 2.46 | 2.93 | 1.93 | |
| Repeat lag | 16 beats on the 172 grid (0.49) | | | a two-bar loop at 86, which fits a repeating guitar hook |

### Section map
Estimated from loudness, the drum share of each window and the spectrum. Times are approximate.

| Time | What the audio does | Tag in v5 |
|---|---|---|
| **0:00–0:23** | **quiet intro** (−27 to −20 dB), almost all melodic content with only light rhythmic touches. Low notes moving between G♯2, C♯3 and D♯3; upper notes around E4, G♯4, B4, C♯5. A C♯-minor figure that repeats | intro: "the guitar hook alone, soft and clean, no drums, a raw female voice floating over it" |
| **~0:23** | **the drums drop in**: drum layer up sharply, 4–6 hits a second | verse 1 opens "the real drums drop in" |
| 0:23–3:00 | the body: −15.4 to −18 dB, with short dips at about 0:45, 1:15, 1:45 and 2:35 between sections | |
| **~3:00–3:15** | **stripped right back**: drum share 14%, sub 6%, the quietest stretch after the intro | the bridge: "piano alone" |
| 3:15–4:25 | full again, sub up to 22%, brightest at ~3:45 | final chorus, outro |
| **4:25–4:26** | **a sharp cut**: from −17 dB to silence in about half a second, no fade | **check by ear.** If the outro is cut off, keep Max Mode on. `[End]` is now at the very end |

**About the intro instrument:** your style mentions "a memorable catchy guitar hook", and the intro is a quiet, repeating, melodic figure with soft attacks before any drums. That's consistent with a picked guitar hook, so the intro tag names it. I can't tell the instrument from the numbers alone. If the intro is something else, tell me and I'll change the tag.

## Correction to my earlier Hide and Seek analysis
While measuring this render I found a flaw in my method. **The "fast flutter" figures I reported before were artifacts, not real sounds.** I searched for repeating volume patterns, but my search window always picked its own shortest allowed lag. That produced "10 per second" (v2), "16 per second" (v3) and "22 per second" (v4), purely from the window settings. Re-checked properly, none of the four Hide and Seek intros has a real fast tremolo. 1-2 has a pulse at about 5.7 per second, which is just sixteenth notes at 86 BPM.

**What this changes:**
- **What you heard stands:** the phone-alarm-like vocal in 1-2 and the film projector in 2-1 were identified by your ears, not by my numbers.
- **My "corroboration" was wrong:** the projector "frame rate" match (v3) and the "piano tremolo" inference (v4) don't hold.
- **v4's pasteable text still contains it:** the intro tag "a mellow piano chord swells and shimmers with a fast tremolo" and the style field's "a swelling shimmering piano chord". "Shimmers with a fast tremolo" rests on the artifact. I'd change it to "a mellow piano chord swells, no drums". Your call: I haven't touched v4.

## What changed from v1 (this file's original)
- **Bracket pseudo-tags removed:** `[Is_MAX_MODE: MAX](MAX) [QUALITY: MAX](MAX) [REAL_INSTRUMENTS: MAX](MAX) [DYNAMIC_VOCAL_STYLE] [MIX: STUDIO MASTER, WIDE STEREO]`.
  - Bracketed parameters like these were found to have zero compliance, and typing MAX MODE does nothing; the Max Mode switch in the app is the real setting.
  - Their intent is now in plain words: "a real drum kit recorded in the studio", "dynamic vocal delivery", "clean punchy mix", "wide stereo".
- **Rapsody's name removed** from the style field and all three verse tags. Artist names are banned from v6 prompts. They're replaced by "confident lyrical female rapper with a warm soulful delivery, dense internal rhymes and intricate wordplay" in the field, and "dense lyrical depth", "precise intricate wordplay" and "poetic storytelling flow" in the tags.
- **Phone ringing and alarm clock effects removed.** You asked for every phone-alarm effect to go on v3, and this reference's intro is a melodic guitar figure, not a ring. If you want them back for this version, say so.
- **Your new guitar hook is featured:** "a memorable catchy guitar hook" in the field; named in the intro, verses 1–3, the final chorus and the outro tags.
- **Your horns are kept, in your words:** "soul samples, subtle horn swells and brass stabs in the choruses and builds", "triumphant horns on the anthemic choruses". In the tags: horns swelling in the pre-chorus, triumphant horns and brass stabs in the choruses, brass stabs in the post-chorus, triumphant horns in the final chorus.
- **Real instruments and raw vocal:** a real drum kit with a tight punch, a warm round bass guitar, guitar, horns, piano on the bridge. The rapper is "raw and close-miked", and autotune is excluded.
- **The live-crowd guards from v2–v4 are carried over:**
  - "Studio recording" opens the field and the performer note.
  - "Crowd chant" became "gang-vocal chant in the studio".
  - "Viral TikTok chant" became a plain call-and-response description.
  - Exclude Styles has live concert recording and crowd noise.
- **Dropped:** "deep philosophical lyrics", which describes the words, not the sound.
- **Verse 3 and the bridge pull back,** matching the reference's stripped stretch at about 3:00.
- **`[End]` added** after "I AM...".
- **Lyrics untouched**, apart from trimming trailing spaces and straightening curly apostrophes.

---

## Lyrics field
Paste everything below the line.
Style field: 886 characters (limit 1,000) · Exclude: 86 · Lyrics field: 4,980 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Studio recording. Female conscious rapper, raw and close-miked, sung soulful hooks. The lead guitar hook carries the melody; drums, bass, horns and piano support it.]

[Intro - the guitar hook alone, soft and clean, no drums, a raw female voice floating over it, adlibs]
Ahhh... [guitar hook enters]
Yeah... (whoo...)
Wake up!
(Hide and seek) (whoo...) 
(Yay...)
Ugh...

[Verse 1 - the real drums drop in, the lead guitar hook carries the melody, conscious rap flow, dense lyrical depth, introspective yet sharp, bass]
The voice from the higher timeline whispered soft and clear
"Imagination's your power — that's the God right here"
Assume the end you want, feel it deep inside
The world reshapes itself to match the vibe you ride
Everyone around you plays the role you cast
Mirror of your inner script — future, present, past
Revise the scene if it don't feel right
Change the state within — watch the outer world ignite

[Pre-Chorus - sung melodic rise, layered harmonies building, the guitar hook rising, soft horn swells underneath]
We playin' hide and seek...
The self hidin' from itself just to feel the peak...

[Chorus - anthemic sung hook, the lead guitar hook loud and front, triumphant horn stabs as rhythm behind it, gang-vocal chant in the studio]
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

[Verse 2 - faster flow, conscious bars, precise intricate wordplay, the lead guitar hook answering the rap, drums and bass locked tight]
WiFi signals tapped to new feed from a parallel life
Passion is the compass — that kick's your frequency in overdrive
Circumstances fade when your state is aligned
Imagination tunes the timeline you will find
All is well right now, no need to force or fight
Joy lights up the path, synchronicities ignite
Reality's a buffet of infinite choice
Pick the dish that excites — raise your inner voice

[Pre-Chorus - building energy, the guitar hook rising, horns underneath]
We playin' hide and seek...
The dreamer lost in the dream for the thrill of the peek...

[Chorus - bigger drop, the lead guitar hook front and center, horn and brass stabs as rhythm behind it, gang-vocal chant in the studio]
Hide and seek — imagination lights the spark
Passion guides the way through the dark
Synchronicity starts to flow
Signs and wonders begin to show
Hide and seek — feel the wish come alive
Imagination and passion collide
Synchronicity opens the door
The dream you imagined is yours evermore

[Post-Chorus - catchy call-and-response chant, the lead calls and the crew answers in parentheses, the guitar hook riffing, brass stabs on the beat]
Hide and seek — with the infinite me! (hey!)
Playin' meek and weak — to reach a new peak! (peak!)
Hide and seek — with the infinite me! (hey!)
Villain and hero — to win game from zero! (hero!)
Hide and seek — with the infinite me! (hey!)
Lover and cheater — to feel love sweeter! (sweeter!)
Hide and seek — with the infinite me!
Wake up a new me — who is thee? (who who?)

[Verse 3 - reflective, poetic storytelling flow, pulled back to bass, drums and the guitar hook]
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
Play the game with wonder — that's eternity...

[Bridge - half-time, spoken-sung, intimate delivery, piano alone]
Try to imagine never wakin' up again...
Now imagine never havin' gone to sleep...
That's the endless scroll — the self in hide and seek

[Final Chorus - full explosion, layered vocals, the lead guitar hook soaring on top, triumphant horn stabs underneath, everything in]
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

[Outro - fading beat, echoing chant, the horns drop out first, the lead guitar hook last to fade]
Hide and seek... meek to peak... (peak!)
Hide and seek... zero to hero... (hero!)
Hide and seek... cheater to lover.. (lover!)
Hide and seek... wake up to new me... (new me!)
Hide and seek... who AM I?! (who who?)
I AM...

[End]
