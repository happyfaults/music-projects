# I Felt You — v6 (piano demoted to a bed)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/I Felt You.wav`

## Style of Music field
Raw and confessional, devastated turning to release, hushed and unhurried, slow-burning cinematic indie ballad in D minor, a low staccato cello ostinato in short detached bursts leading throughout, with piano only holding quiet sustained chords underneath it, low dark contralto female voice, chest-heavy and close-mic'd, rising to a full belt on the choruses, almost no drums, a bare heartbeat kick and trembling string section swelling underneath, string counter-melodies, heavy reverb around the voice, very dark mid-forward mix, almost no top-end air, low end in the bass register rather than the sub, near-silent verses opening into full orchestral choruses, cinematic orchestral ballad

## Exclude Styles field
piano melody, piano lead, driving drum kit, distorted electric guitar, live concert recording with audience noise, big final hit, hard stop ending, cymbal crash ending, abrupt ending

## Sliders

**Model: v6, not v6-wild.**

**1 — No audio reference**
Style Influence 78 · Weirdness 35 · **Variety 0**

**2 — With audio reference**
`I Felt You.wav`. Upload a 30–60s clip: under 15s loops verbatim, over 60s fragments.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Preserve the track, re-render production | 60–70 | 30–40 |
| Preserve melody, re-render atmosphere | 55 | 45 |
| Reference as a loose starting point | 30–40 | 60–70 |

> **Clip from around 90–150 s.** The first 60 s sits at −25.6 to −21.4 dB — the quietest opening
> of any of your renders — so a clip from the top gives Suno almost nothing to work from.

## Measured from the reference render
`I Felt You.wav` — 4:44, tuning +4.0 cents

The old file carried **three style blocks that contradicted each other**. The measurements settle
most of it.

| | Block 1 | Block 2 | Block 3 | **Measured** |
|---|---|---|---|---|
| Tempo | 85 BPM | 72 BPM | 72 BPM | **unpinnable — see below** |
| Key | — | C minor | C major | **D minor, 0.81 / 0.84** |
| Drums | "almost no drums" | "driving drum kit, floor toms, crashing cymbals" | "cinematic drum kit, heavy kick and snare" | **9.8% percussive — the lowest of any of your tracks** |

**Block 1 was right about the drums, decisively.** Blocks 2 and 3 describe a record with a driving
kit that is not in this audio.

**Both stated keys were wrong.** D minor at 0.81 / 0.84; second and third place (G minor, B♭ major)
are D minor's own relatives, which corroborates rather than competes.

**Tempo cannot be pinned.** Estimates return 86, 112 and 172 depending on method and window, and
with percussion this sparse, beat tracking is unreliable. Note 172.3 halves to **86.1** — essentially
Block 1's 85. That is the most musically plausible reading, and it is why the style field carries
`slow-burning` and no number.

| | Measured | Note |
|---|---|---|
| Percussive fraction | **9.8% — your lowest** | "almost no drums" confirmed |
| Centroid | **1677 Hz — by far your darkest** | next darkest is 2195 Hz |
| Air 6–11 kHz | **8.7% — your lowest** | almost no top-end air |
| Spectral flatness | **0.011 — your most tonal** | strings and piano, very little noise |
| Dynamic range | **22.8 dB — your widest** | |
| Bass 60–250 Hz | 17.5% vs sub 5.8% | low end in the bass register, not the sub |
| Melodic band active | 69.0%, CV 0.70 | intermittent — the sparse-ballad signature |

### Arc — an 11.7 dB build
−25.6 dB at the open, rising to −13.9 dB by 3:30. The quietest opening of any of your renders.
The outro window shows sub jumping to **16.2%**, which is worth a listen — something low and
sustained is sitting under a section the old tags describe as stripped-back piano and cello.

### On the voice
The pitch tracker could not isolate the vocal — it kept locking onto the cello and sustained bass.
The upper quartile sits D4–A4, which is alto/mezzo *or* a male belt. **Unresolved by measurement**;
set by your call to a low contralto female.

### Articulation: where the cello figure actually lives
Median per-note half-decay across the full 4:24, in 12-second windows:

| Window | Half-decay | Reads as |
|---|---|---|
| 0–12 s | **0.406 s** | legato / sustained |
| 12–264 s | 0.041–0.104 s | **staccato — every window** |
| 264–276 s | 0.255 s | detaché, softening into the outro |

**The staccato figure runs 0:12 to 4:24 — about 95% of the track.** The legato cello is a
twelve-second opening gesture, not the record's string identity.

v4's style field had this inverted: it led with `mournful legato solo cello`, which is global and
would have pushed sustained bowing across the whole song. Corrected to
`a low staccato cello ostinato in short detached bursts`. The legato stays where it belongs — in
the `[Intro]` tag, scoped to the twelve seconds it describes.

**Measured detail of the figure** (sampled at 0:42–0:48): median half-decay **0.046 s**, ~6.4 notes
per second in *bursts* rather than an even pulse, pitches cycling **B1 – C2 – D2** with a rise to
D3. Median C2 is the cello's lowest open string. Note also that the 40–64 Hz band — below anything
a cello can play — is active 62.5% of the time, so there is a sustained sub layer underneath the
ostinato, not cello alone.

Timbre is not measurable: attack, decay, pitch and register all fit a cello, but they would equally
fit a low synth pluck or a sampled string library.

### Keeping the piano subordinate
Reported symptom: naming `sustained grand piano` promoted the piano to lead melody instead of a bed.

The adjective was never the problem. **The noun outranks its modifier** — `grand piano` reads as a
member of the cast entitled to a part, and `sustained` is the qualifier that gets dropped first.
The same asymmetry made `no half-time` keep slipping on *Bitches Don't Speak* while `half-time`
registered every time. Compounding it, the clause joined the two instruments with **`and`**, which
is grammatically a list of equals — nothing in the syntax said one served the other.

| | Before | After |
|---|---|---|
| Style field | `…cello ostinato in short detached bursts **and** sustained grand piano` | `…cello ostinato in short detached bursts **leading throughout**, with piano **only** holding quiet sustained chords **underneath it**` |
| Exclude Styles | — | **`piano melody, piano lead`** in first position |

Hierarchy now lives in the syntax (*leading throughout*, *only*, *underneath it*) rather than in an
adjective, and the unwanted **role** is excluded rather than the instrument.

**The reference does not strongly support a sustained piano anyway.** Sustain ratio across the body
of the track — frames carrying harmonic energy with no recent onset — is **30.3%**, and every mid
band reads *mixed* rather than *sustained*. The record is dominated by struck, short events. That
phrase entered this file from the auto-generated Block 2 and 3 descriptions, and it was describing
a piano role the audio does not clearly have.

If the piano still takes the melody, the next lever is removing the word from the style field
entirely and naming it only in the section tags that want it — or replacing it with
`warm sustained harmonic bed`, which contains no piano token to promote.

`baritone female` has been rewritten as `low dark contralto female voice`. Baritone is a male
range, so the original phrasing was asking for something contradictory — contralto is the term
for the dark low female voice it was reaching for.

---

## Lyrics field
Paste everything below the line. **Nothing else** — the old file had a third style block
sitting below the lyrics after a `---`, which would have been sung if pasted.
Lyrics field: 2484 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Low dark contralto female voice throughout, chest-heavy and close, rising to a full belt on the choruses. No male vocals.]
[Intro - solo cello legato melody over sustained piano chords, no drums, very quiet]

[Verse 1 - low contralto lead, close and confessional, piano and cello only]
I ripped myself open just to feel something real
Watched my own light bleed out across the dark
I was screaming your name before I even knew it Falling so long I forgot I had a heart

[Pre-Chorus - strings entering, building volume]
I thought the cold was forever
I thought the silence won

[Chorus - full band and strings enter, belted lead, orchestral percussion]
Then I felt you
Like a knife in the ribs I didn’t want to pull out
Like the first breath after drowning in my own mouth
You came down, down, down
No warning, no sound
Just your hand on the wound I made
And the whole world stopped
Yeah I felt you
Like the last match in a house on fire
Like the only prayer I never dared to say out loud

[Cello ostinato hits - low staccato bursts, sudden, piano drops to sustain]


[Verse 2 - drums out, piano and strings continue, voice close again]
I wore this skin like a lie I couldn’t take off
Walked these streets like a ghost who forgot how to die
Till the air turned sharp
Till my lungs forgot how to lie
Till your shadow touched the place I buried alive

[Pre-Chorus - vocal intensity rising, strings building]
I was the scream, the cut, the fall
You were the hush that ended it all

[Chorus - full band and strings enter, belted lead, orchestral percussion]
Then I felt you
Like a knife in the ribs I begged you to twist
Like the first breath after choking on my own fists
You came down, down, down
No mercy, no crown
Just your mouth on the scream I couldn’t finish
And the whole world stopped
Yeah I felt you
Like the last match in a house on fire
Like the only prayer I never dared to say out loud

[Cello ostinato hits - low staccato bursts, sudden, piano drops to sustain]


[Bridge - stripped back, vocal ad-libs, sparse]
I don't want the sky back
I just want the quiet
Where your heartbeat
Is the only sound I know

[Final Chorus - fullest arrangement, soaring belted vocal]
Now I feel you
Like a knife in the ribs I never want to pull out
Like the first breath after drowning in my own mouth
You came down, down, down
And the fall turned into flying
Every lifetime, every cry
Led me back to the place
Where I finally stopped dying

[Outro - drums and guitar fade, piano and cello remain, quiet and unhurried]
We were never lost
We were only waiting for...
For the fall to finish
So the rising could begin
I'm here
I'm here
I am here...
[cello fading out]
(Ooh-ooh-ooh)
I'm here
[End]
