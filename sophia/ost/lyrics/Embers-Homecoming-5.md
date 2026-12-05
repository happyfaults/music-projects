# Ember's Homecoming — v5 (1970s piano rock epic, female vocals)

Built from `Embers-Homecoming-4.md`: same lyrics, same raw vocal and real-instrument approach, no energy drop after the solo. The arrangement is rebuilt as a multi-part 1970s piano rock epic in the manner of one famous six-minute suite, sung by a female lead and a multitracked female choir. The song is never named in the prompt.

## Audience Influence Reference
**Recommended: no audio reference** for the first renders. This is a new style, and both Ember's references would pull it back toward the ballad.

If you want one, use `/Users/kt/Downloads/sophia-ost/Ember's Homecoming (V3) 7 (Cover) 5-1.wav` (the v2 reference), not V4 2:
- V3-7 is already in **B♭ major**, the home key of this style.
- V3-7 is the most dynamic render measured (18.7 dB).
- V4 2 is in D minor, and it has the post-solo energy drop you don't want.

## Style of Music field
Theatrical and cathartic, raw and grand, a multi-part 1970s piano rock epic in B-flat major, moving from a cappella harmonies to piano ballad to operatic choir to hard rock and back to a quiet piano close, a grand piano played with flair at its heart, raw unpolished female lead vocal, close-miked, audible breaths, voice cracking with emotion, a wall of multitracked female choir harmonies stacked dozens deep in call and response, a singing melodic electric guitar through a cranked vintage valve amp with layered harmonized guitar lines, bass guitar and roomy tape-saturated acoustic drums, timpani and a gong, the operatic bridge staying at full intensity straight out of the guitar solo, dense saturated analog tape, wide stereo choir, mid-1970s art rock opera

## Exclude Styles field
synthesizers, electronic beats, autotune, male vocals, cinematic trailer sound design

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference (recommended)**
Style Influence 80 · Weirdness 40 · **Variety 0**

**2 — With V3-7 as a loose starting point**
Audio Influence **30–40** · Style Influence 60–70. Higher than that and the ballad wins over the epic.

**Max Mode toggle** (the app switch, not the words): the v6 FAQ lists it for longer tracks and for consistency when a track drifts halfway through. A multi-part suite is exactly that case. Turn it on if sections lose the thread or the render cuts off before the gong.

## The style, researched
What makes that recording sound the way it does, and how each piece is translated without naming it:

| What the record does | Source | In v5 |
|---|---|---|
| A suite of distinct sections: a cappella intro, piano ballad, guitar solo, operatic passage, hard rock section, slow outro | music theory analysis; recording history | the style field names the journey; each section tag names its part |
| Home key B♭ major for the ballad; the guitar solo and the rock section lift to E♭; the outro returns to B♭ | music theory analysis | "in B-flat major" in the field; the solo tag says "the key lifting"; the operatic bridge "keys shifting" |
| Vocal harmonies built one part at a time and bounced, three tracks per part, some parts copied up to eight generations, the opera taking about three weeks | engineer's account | "a wall of multitracked female choir harmonies stacked dozens deep", sung by the same female voice multitracked |
| Dense vocal stacks forming four-, five- and six-note chords in call and response over shifting keys | music theory analysis | the operatic bridge: raw lead calls, massive stacked choir answers |
| Guitar through a Vox AC30 driven hard by a treble booster, few effects; the guitarist wanted to "sing a verse on the guitar" with a new melody | guitarist interview | "a singing melodic electric guitar through a cranked vintage valve amp", "played like a voice singing a new verse" |
| Piano at the heart, played by the singer | recording history | "a grand piano played with flair at its heart" |
| Drum tracks distorted by repeated tape copying, which became a trademark sound | engineer's account | "roomy tape-saturated acoustic drums", "dense saturated analog tape" |
| A gong at the end | recording history | `[Final chord left softly unresolved, a single gong rings out]` |
| The outro holds an unresolved seventh over the final chord | music theory analysis | "final chord left softly unresolved" |
| The rock section returns to a steady four-on-the-floor pulse | music theory analysis | hard rock break and final chorus: heavy riff, pounding drums |

**Not used:** the song's title, the band's name or any member's name. Artist names are banned from v6 prompts, and naming the record would make Suno try to reproduce it.

## How the Ember's sections map onto the suite

| Ember's section | Suite part | Tag in v5 |
|---|---|---|
| Intro + "(Hmm...)" | a cappella intro | **now sings two lines**: "The silence was never the end of the tune / Just the breath before the light breaks through", then a separate `[Piano Intro]` |
| Verse 1, pre-chorus, chorus 1 | piano ballad | solo piano and whisper; the choir swells; bass and drums enter at the chorus |
| Verse 2, pre-chorus, chorus 2 | piano ballad, building | a guitar line answers the vocal; the choir thickens; **chorus 2 cut to its first four lines**, surging into the solo |
| Guitar solo | the melodic solo | a singing guitar through a cranked valve amp, a new melody, the key lifting, harmonized lines at the peak |
| Bridge | the operatic passage | **rewritten as call and response**: the lead sings each line, the choir shouts an answer drawn from it |
| Drum-fill instrumental | the hard rock section | a heavy riff, the band at full force |
| Final chorus | the hard rock section, sung | heavy guitars, the whole choir behind a belting lead |
| Outro and closing instrumental | the slow outro | piano and voice, soft harmonized guitars, the hook one last time |
| Closing line | the ending | unresolved final chord, a gong, `[End]` |

## Lyrics re-arranged for the suite
Three changes, each to make the words behave like the suite rather than a verse-chorus ballad. Your words are kept throughout; `Embers-Homecoming-4.md` still has the original order.

1. **The a cappella intro now has words.** The original suite opens with sung, questioning lines in bare harmony, not a hum. "The silence was never the end of the tune / Just the breath before the light breaks through" moved from the bridge to the very start, after your "(Hmm...)". They state the whole song's idea before a single instrument plays. The piano then enters under its own `[Piano Intro]` tag, so the a cappella stays truly bare.
2. **Chorus 2 is cut to its first four lines.** A suite keeps moving; it never repeats a full chorus three times. The half chorus keeps the melody word for word, then surges straight into the guitar solo, which also keeps the energy up. The full chorus still appears twice, in chorus 1 and the hard rock final chorus.
3. **The bridge is now operatic call and response.** The operatic passage on the record is short shouted phrases traded between voices. Each of your bridge lines now gets a choir answer in parentheses, built only from its own words: (Distance! Distance!), (Closer! Closer!), (Let it flow!), (Ember! Ember to glow!), (Through fire! Through lifetimes!), (SILENCE!). Parentheses are sung as backing ad-libs rather than lead lines. The bridge tag tells Suno the choir shouts those answers.

**Not changed:** verse 1, verse 2, both pre-chorus, chorus 1, the final chorus, the outro and the closing line. The final chorus stays full-length as the hard rock climax.

**If one change doesn't work:** the a cappella lines are the most likely to come back with instruments under them. If that happens, add "no piano, no drums" to the intro tag before changing anything else.

## One deliberate departure: no stop before the opera
On the original record, the music stops dead after the guitar solo and the operatic passage starts sparse. You asked for no energy loss after the solo, so the operatic bridge here comes in **at full intensity with no pause**, in two places:
- **Bridge tag:** "at full intensity straight out of the guitar solo with no pause".
- **Style field:** "the operatic bridge staying at full intensity straight out of the guitar solo".

If you'd rather hear the authentic dramatic stop, change the start of the bridge tag to "a sudden stop, then staccato piano and the choir answering, building to full intensity". Change only that.

## What changed from Ember's v4
- **Strings, cello, double bass and acoustic guitar removed.** The original record has no orchestra; the stacked choir does that job. The real instruments are now a 1970s four-piece (piano, electric guitar, bass guitar, drums) plus timpani and a gong.
- **Female vocals throughout.** The performer note says the choir is "the same female voice multitracked", and "male vocals" is in Exclude Styles. The original's choir mixed voices, and without that Suno would likely add men.
- **The raw lead stays raw:** close-miked, audible breaths, voice cracking. The polish comes from the stacked choir around her, not from smoothing her voice.
- **The key changed** from v4's D minor (from the V4 2 reference) to B♭ major, the home key of the original. That's also the key of V3-7, the strongest Ember's render.
- **"Clear airy top end" became "dense saturated analog tape".** This style is warm and saturated, not airy.
- **The gong and the unresolved final chord** are new, at the very end.
- **Lyrics re-arranged** for the suite: see "Lyrics re-arranged for the suite" above. The outro and closing line are untouched.

---

## Lyrics field
Paste everything below the line.
Style field: 765 characters (limit 1,000) · Exclude: 85 · Lyrics field: 4,433 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[1970s four-piece rock band with real instruments: grand piano, electric guitar through a cranked vintage valve amp, bass guitar, acoustic drums, timpani, gong. Solo female lead: raw and unpolished, close-miked, audible breaths, voice cracking with emotion. Choir: the same female voice multitracked into a huge stacked harmony choir. Every voice is female.]

[Intro - a cappella, the lead and stacked multitracked female harmonies alone in close harmony, no instruments]
(Hmm...)
The silence was never the end of the tune
Just the breath before the light breaks through

[Piano Intro - the grand piano enters alone with a simple melodic hook]

[Verse 1 - piano ballad, near whisper, solo grand piano only, breathy close vocal]
I wandered the furnace where shadows take hold
Forgotten the flame that once warmed my soul
Life on this Earth, a forge of the heart
Uncomfortable fire, tearing me apart
Ember to glow, from light to the dark
The song that was silenced now beats in the spark

[Pre-Chorus - soft stacked choir harmonies swell under the piano]
Every scar was a whisper, every ache a key
Unlocking the silence that was never me

[Chorus - emotional swell, bass guitar and drums enter, the choir answering behind the lead, vocal opening up, the piano hook returns at the end]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone
No longer ashamed, we breathe to thrive
No longer blamed, we no longer cry
Serenity takes hold – as embers become gold
Silence unfolds a light that now glows

[Verse 2 - raw, building intimacy, piano, bass guitar and drums, a gentle guitar line answering the vocal]
The world spun its stories of loss and of gain
But under the ashes, the memory remained
Furnace of trials, where the weak become strong
The song that was silenced now fills every wrong
Light to the ember, the glow in the pain
The robe of the flame wrapping home once again

[Pre-Chorus - rising piano arpeggios, voice cracking]
Every tear was a river, every night a door
Leading back to the fire we can't ignore

[Chorus - bigger swell, full band, the stacked choir thickening, vocal soaring, cut short as the band surges straight into the guitar solo]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone

[Guitar Solo - a singing melodic electric guitar through a cranked vintage valve amp, played like a voice singing a new verse, the key lifting, layered harmonized guitar lines at the peak, full band driving underneath, no vocals]

[Operatic Bridge - theatrical, at full intensity straight out of the guitar solo with no pause, staccato pounding piano, the raw lead calling each line and a massive stacked female choir shouting the answers in parentheses, timpani rolls, keys shifting, climbing higher with every line]
Every fall a lesson through distance's dance
(Distance! Distance!)
To appreciate closeness from a fleeting chance
(Closer! Closer!)
Breathe the separation, let the memory flow
(Let it flow!)
Ember to glow in the silence we know
(Ember! Ember to glow!)
A song shaped through fire, carried through lifetimes
(Through fire! Through lifetimes!)
Waiting for the moment YOU EMBRACE THE SILENCE!
(SILENCE!)

[Hard Rock Break - instrumental, a heavy riff on cranked valve-amp guitars, pounding tape-saturated drums, the band at full force, launching the final chorus]

[Final Chorus - hard rock, heavy guitars and pounding drums, the whole stacked choir behind a raw belting lead]
When we stop burning, the flame remembers its robe
Sings the homecoming song through embers that stroll
Each hardship becomes a purified note
Each sorrow becomes a softened tone
No longer ashamed, we breathe to thrive
No longer blamed, we no longer cry
Serenity takes hold – as embers become gold
Silence unfolds a light that now glows

[Outro - slow and spacious, the band falls away, solo piano and voice, soft harmonized guitars weeping underneath]
Embers to gold – a light that now glows
Embers to gold – a light that now glows
Embers to gold...

[Instrumental - the piano hook returns one last time]

[Layered choir fade, piano echoing into silence]
"The lights became one… and their song was silence no more"

[Final chord left softly unresolved, a single gong rings out]
[End]
