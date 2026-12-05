Fidelity Playbook · Suno v6

# The Signal Chain

What actually moves audio quality in Suno, ordered the way the signal flows — and which of the tricks in circulation survive a look at the evidence.

Updated **12 Sep 2026** Current model **v6** · use **v6**, not wild Style **1,000** · Lyrics **5,000** Tempo: **describe, don't pin** Variety **0** Artist names **banned**

Three days on: the docs arrived, and four things are now settled

Suno replaced its entire model line on **9 September 2026**. On the same day it published **four v6 help articles** — *What's new in v6*, a *v6 FAQ*, *Current Models: v6*, and updated Custom Models guidance — and then stopped. Nothing official has appeared since. That three-day-old set is the entire record, and it answers more than the launch post did.

What it does *not* answer is prompting craft. The **Creative Sliders article was last edited 3 June 2025** and doesn't mention Variety or Max Mode at all. The **Simple Mode article dates to December 2025** and never mentions attachments. The **Model Timeline is gone** — replaced by a page listing only live models, so there is no longer an official version history. And the newest prompting guidance is still the **V4.5 article from 2 May 2025**.

Three days on there is still **no controlled v6-versus-v5.5 comparison anywhere**. Early reaction is genuinely split — one widely-quoted user says the audio is "100,000,000× better," another calls it "muffled, dull and strangely lifeless." Both are single unreplicated anecdotes pointing opposite ways. Quality direction is unestablished; treat anyone confident about it as guessing.

## What actually changed

Three facts are documented in Suno's own launch post. Everything past them is inference.

Use this one

v6

Suno's words: *"reliable, precise and consistently delivers polished music."* That is the fidelity variant. Pro/Premier.

Not this one

v6-wild

*"Less predictable and more varied… unexpected, textured and ambitious."* Explicitly the anti-fidelity option. A separate model, not a preset.

Free tier

v6-mini

Faster and lighter — but no downloads and no commercial rights, so it is irrelevant to any finishing workflow regardless of how it sounds.

✓

### v6-wild drifts tempo. v6 does not.

**Tested here, not read somewhere.** The same style field and lyrics, generated on both models: on `v6-wild` the track audibly speeds up over its length; on `v6` it holds. One variable changed, and the drift went away.

That is worth knowing because the instinct on hearing acceleration is to hunt the prompt for a word that caused it — and there isn't one. No vocabulary in that field meant "accelerate." Drift is what *"less predictable and more varied"* looks like in practice; it is the model behaving as designed, not a prompt defect.

Corroborating this from the other direction: the v6 FAQ positions the **Max Mode** toggle for consistency and for tracks that *drift halfway through*. Suno built a remedy for this symptom, which implies they expect it. If you want wild's texture and need it to hold tempo, that toggle is the documented lever — but switching to v6 is free and worked.

△

### The training data is a clean break

v6 is reported as *not* trained on the data behind previous versions — a genuine reset rather than a licensing wrapper over the same weights, following settlements and partnerships with Warner Music Group, BMG and Believe. Practically: assume nothing about v6 behaviour carries over from v5.5 experience. A model retrained from different material can have different priors about genre words, artist names, and production vocabulary.

△

### The official prompting guide is now three generations stale

Suno's newest prompting article is still *"Create in V4.5: Detailed Style Instructions,"* dated 2 May 2025. It is the source for the conversational-prompt guidance this page relies on, and it has not been revisited for v5, v5.5 or v6. The only v6 prompting signal is by example in the launch post, and those examples are impressionistic — *"make a song that feels like midnight on a rooftop."* That is weakly consistent with natural language continuing to beat tag lists, and it is marketing copy, not evidence.

△

### A real Max Mode toggle now exists — which is not the same claim

Coverage of the launch walkthrough reports a **Max Mode toggle** in v6's Advanced Mode, alongside Weirdness and Style Influence (both still defaulting to 50) and a new **Variety** control. A UI toggle called Max Mode is a different thing from typing `MAX MODE` into the style field, which is the claim this page debunks. A similar toggle existed in v4 beta and was pulled — that toggle is exactly what the prompt-hack myth grew around. If the switch is there, use the switch.

This is one secondary source working from a video, not hands-on. Confirm in the app.

## Settled since launch

Six things that were unknown on day one and are now answerable. Four come from Suno's own documentation; two from the only hands-on work with a method behind it.

✓

### Set Variety to 0 for anything fidelity-critical

The v6 FAQ is unambiguous: Variety *"adjusts style prompt variation; set to 0 to maintain full control."* Suno's own instruction — zero it to keep control of your text — is the single most actionable setting to come out of the launch.

One outlet claims it rewrites style prompts into something "shorter and weaker." That vivid detail cites a source that describes the control differently, so treat the degradation claim as unsubstantiated. The *direction* is corroborated by Suno itself, and zeroing it is safe under either reading. Note the Creative Sliders help article still doesn't document Variety at all.

✓

### Max Mode is not a quality feature — officially

The v6 FAQ positions the Max Mode toggle as an *optional paid feature* for **longer tracks, Covers, style transfers and consistency** — for when a track drifts halfway through. It is not advertised as a fidelity improvement, and no controlled on/off comparison has been published by anyone.

So the picture is now complete: typing `MAX MODE` into the style field never did anything, and the real toggle it was confused with turns out to solve drift, not quality. One source claims it doubles credits; the FAQ confirms only that it costs extra.

✓

### Character limits are unchanged

**Style 1,000 · Lyrics 5,000 · Exclude Styles 1,000** — identical to v5.5. This comes from reading the `maxlength` attributes off the live v6 composer, which is verifiable inspection rather than assertion. Suno has still never published these numbers.

One change nobody has tested: the **Title field now carries no `maxlength` at all**, where it was 100 characters. A server-side cap may still exist.

✓

### Bracket tags still work — and carry performance direction

The strongest single piece of evidence so far: v6's own auto-description of a finished track named a *"whispered French bridge"* — a detail that existed only inside a section cue in the lyrics field, written as `[Bridge | Female — Whispered…]`, and nowhere in the style prompt. That shows v6 parses performance direction inside brackets, including pipe-delimited compound cues, not just section labels.

Still unknown: whether lyric bleed — tag text getting sung — happens more or less than on v5.5. Nobody has reported either way.

✓

### Your Custom Models and back catalogue survived

The v6 FAQ confirms Custom Models *"automatically get upgraded so that v6 powers your model moving forward"* — **no retraining needed**. Old generations stay playable, shareable and downloadable, with original files unchanged. Personas were not retired either, though the Personas article hasn't been touched since December 2025 and says nothing about v6.

**The catch that matters for a back catalogue:** extending, remixing or editing an old track now runs that new iteration through v6. Suno's own wording is that results *"may sound different from the original generation."* Your finished v5.5 files are safe; anything you build *onto* them is a v6 continuation.

✓

### Downloads are now the bottleneck, not credits

Effective 3 September: **Free 7 lifetime · Pro 20/month · Premier 60/month**, no rollover. Pro also gets 2,500 credits — roughly 500 generations. So the great majority of what you can generate can only ever be a draft.

This inverts the usual optimisation. Iteration is cheap; *selection* is the scarce resource. One useful exception: **stems do not count against the cap**, which makes a stems-into-Logic finishing workflow cheaper than downloading mixes.

## The prompt box is now conversational

Advanced mode is intact — style field, lyrics field, exclude styles, sliders. What changed is the simple side, which became a chat box that takes attachments. Everything below in quotes is Suno's own wording; Suno never uses the words "Simple mode" or "Advanced mode" in the launch post, and has published nothing else.

◆

### Multimodal input

*"Create with text, audio, images and video… start with a written idea, voice memo, visual or video and turn it into music."*

◆

### Combining sources in one request

*"Build a mashup from multiple sources in one request. Combine elements from your different songs and describe how they should work together."*

"Take the vocals from x, drums from y, and add new lyrics about losing control, make it 80s synthwave"

Note **"your different songs"** — this example may operate on your own library rather than arbitrary uploads. Unconfirmed.

◆

### Element extraction by timestamp

*"Sample, isolate and build a new beat in a single workflow."*

"Sample the riff at 0:45, isolate the guitar, build a beat around it"

That one sentence is the *entire* documented evidence for timestamp references. It establishes that `M:SS` appears in Suno's own copy and that "riff" and "guitar" are understood. It establishes nothing about tolerance, ranges, or any other instrument name.

◆

### Section editing in plain language

*"Edit part of an existing song using plain language. Change one section while preserving everything else you already love."*

"Change the chorus so it's sung by a gospel choir"

◆

### Single-lyric editing

*"Update a single lyric without rebuilding the entire song. Change one word or line while leaving the rest intact."*

"Change the lyric from 'love' to 'light.'"

Three things to be careful about

**The "x" and "y" are almost certainly placeholders.** Nothing indicates Suno assigns attachments literal labels. There is no documented naming, indexing or positional convention — the surrounding sentence says "*describe* how they should work together," which reads as free-form language. Anyone selling you a reference syntax this week invented it.

**"Preserving everything else" is marketing language, not a technical claim.** Suno has not said whether language-driven editing is the old Replace Section with a chat front-end, a new audio-inpainting model, or something else. The old Replace Section re-rendered a whole new song and never claimed sample-identical preservation. Assuming bit-for-bit is speculation; so is assuming full regeneration. This is the most important open question here, and it decides whether you edit in Suno or in Logic.

**No mechanics are documented at all:** accepted file formats, size caps, audio or video duration limits, how many files per prompt, or whether attachments work in Advanced mode too. The old audio-upload limits are no guide — Suno's two help articles on that contradict each other (60 s free / 8 min paid, versus 6–120 s) and both predate v6.

◆

### One hands-on note worth having

The only genuine first-hand account found so far generated across all three v6 models and recommends keeping the new **Variety** control *off*, reporting that it rewrites your style prompt. One person's experience, but it is someone who actually used it — and a control that rewrites your carefully ordered field is worth knowing about before it does.

Rollout was staggered, so access may be inconsistent for a while.

## Three corrections to the existing KB

These overturn or narrow entries in `suno_prompts`. They were established on v5.5; the reasoning behind each is about sourcing and evidence rather than model internals, so it survives the cutover even where the measurements don't.

### MAX MODE does not hold up

style_technique_02_max_mode — "quality signal that primes Suno toward higher-fidelity generation"

The claim traces to a single Reddit post, then one non-blind YouTube test with n≈2 and no seed control. That test's own falsification check failed: swapping `MAX` to `MIN` did not degrade the output. Independent tag-compliance work puts the whole family of bracketed pseudo-parameters (`[Reverb: 30%]`, `[Compression: Medium]`) at zero compliance. Nothing on help.suno.com, the blog, or release notes mentions it.

A real "Max Mode" toggle did briefly exist in v4 beta and was pulled — that's the kernel of truth the myth grew around. Keeping the words costs you nothing but a few characters of a front-weighted field, which is the most expensive real estate in the prompt. **Spend those characters on a descriptor instead.**

### Stop pinning a BPM number — describe the tempo instead

style_technique_06 — "\[tempo adjective\] \[genre\] at \[BPM\] BPM… lands within approximately ±5 BPM"

The ±5 figure came from one blog with no experiment behind it, and the whole formula solves the wrong problem. A pinned number buys precision you rarely need and spends flexibility you usually want. **The genre word already carries tempo** — with no number, Suno falls back to the typical range for whatever you named, so `uptempo trap` and `uptempo boom-bap` land in completely different places. Getting the genre precise is what buys accuracy while leaving the number free.

**Never use a numeric range** — `90-100 BPM` is worse than nothing. There's no evidence Suno interpolates between two figures, and digits are exactly the token type that can end up sung.

The measured BPM still belongs in the file — as a *measurement* in the reference block, not as an instruction in the style field. It's how you check what came back, and it's what makes splicing across generations line up.

### Artist names are now banned outright

Previously filed as "unreliable, may be filtered" — practitioner-grade

Suno's Chief Product Officer stated on the record, via Bloomberg, that **real musicians' names are banned from v6 prompts**. This upgrades a soft practitioner finding into official policy, and it is the predictable consequence of the Warner, BMG and Believe licensing deals.

The *mechanism* is undocumented — nobody has established whether a name is hard-rejected, silently stripped, or soft-filtered, nor how broadly it matches: band names, producer names, "in the style of" constructions. Worth testing early if you have style fields carrying them.

Practically this changes nothing about method. Describing the sound instead of naming the artist was already the better prompt; it is now the only one.

### Premier buys no extra audio fidelity

(not yet in KB)

Pro and Premier ran the identical v5.5 model. Suno's pricing page made no audio-quality claim for Premier — it bought credits, Studio, a third stem-split mode, and download headroom. The one genuine fidelity gap was **Free vs paid**, and it was a model gap.

**Under v6 the shape holds but the names changed:** v6 and v6-wild are both Pro/Premier, free gets v6-mini, and no quality claim is made for one paid tier over the other. Free is still the real cliff — v6-mini carries no downloads and no commercial rights. The mobile-app MP3 trap is unverified on v6; assume it persists until you check.

## Stage 01 — The style field

1,000 characters on v4.5/v5/v5.5, front-weighted. This is where most of the fidelity is won or lost.

01.1

### Natural language beats tag stacks — now with data

The one published controlled experiment (n=50, blind-scored, structured JSON vs. natural prose for the same concept) put natural language ahead by \~23% overall, +37% on rhythmic coherence, +36% on style accuracy. The most useful number: **machine-formatted prompts leaked into the sung lyrics 36% of the time versus 4%**. Suno's own v4.5 docs say the same thing — "your instructions can now include a more conversational prompt."

This vindicates the KB's core rule. It also means the popular "4–7 descriptors, keep it terse" advice is asserted, never tested, and points the opposite way from Suno's own guidance.

01.2

### The real failure mode is lyric bleed, not "mud"

Long prompts don't degrade by descriptors "fighting each other" — that's folklore. They degrade when the field reads as prose Suno can sing. Quotable sentences, ALL-CAPS words, and anything that scans as a lyric can end up in the vocal.

- Write in **descriptive fragments joined by commas**, not full sentences with subjects and verbs.
- No ALL-CAPS in the style field — save caps for the lyrics box, where they signal attitude.
- No quoted phrases, no second person, no imperatives ("make it soar").

01.3

### Perceptual words work; process words don't

The split isn't "mixing terms work / don't work." Suno's glossary actively offers reverb, delay, compression, distortion, filter, EQ and panning as prompt vocabulary. What fails is naming a *technique* instead of a *sound*.

- **Works:** warm analog compression, tape saturation, close-mic'd and dry, wide stereo image, bright crisp high end, full-bodied, room-mic drums, hall reverb.
- **Weak:** "sidechain compression" — write *pumping*. It only functions as a genre token that drags in house associations.
- **Weakest:** "wide dynamic range." Suno's output is loudness-normalised and limited by default; you're arguing with the house style. Get your dynamics back from stems in Logic, not from the prompt.

01.4

### Tempo and energy: describe, don't pin

`mid-tempo` is standard music writing and appears constantly in the text the model learned from. `low tempo` and `high tempo` are not — nobody writes that way. The natural phrasings are *slow* / *downtempo* and *uptempo* / *driving*. Use the words that appear in real music description and you inherit better associations.

Suno documents its own tempo vocabulary in the music glossary, with ranges — officially sanctioned, and each term is a band rather than a point:

| Glossary term | Range | Useful for |
| --- | --- | --- |
| Adagio | 66–76 BPM | ballads, half-time hip-hop, slow soul |
| Andante | 76–108 BPM | boom-bap, mid-tempo R&B, most rap |
| Allegro | 120–168 BPM | house, dance-pop, trap grids |
| Presto | 168–200 BPM | drum and bass, hardcore, fast trap |

01.5

### Keep tempo and energy separate

"High energy" does not mean fast. A half-time trap track at 80 feels slow and is relentless. Conflating the two is the most common way to end up with something quicker than intended. Pick one word for speed and a different one for intensity.

- **Slow** — slow-burning, unhurried, spacious, languid, downtempo
- **Middle** — mid-tempo, loping, strutting, rolling, head-nodding, steady
- **Fast** — uptempo, driving, propulsive, urgent, brisk, breakneck

These beat bare speed words because they carry groove as well as rate.

01.6

### Subdivision language is the real lever

`half-time feel with double-time hi-hats` describes a groove without fixing a number, and it decouples how a track *feels* from where the grid sits. That's more flexibility than any tempo adjective gives on its own — and it's why a record can read as both slow and relentless.

A good flexible formulation is **\[feel adjective\] + \[precise genre\] + \[subdivision\]**: `strutting mid-tempo boom-bap with a half-time backbeat`. No number, and three independent constraints to triangulate from.

The glossary is official; the rest of this is v5.5-era practitioner knowledge. Nobody has tested tempo language on v6.

## Stage 02 — Lyrics box & meta tags

Highest-leverage control in the whole system, and the one most people underuse.

02.1

### Parameterised section tags

A bare `[Chorus]` is a structural marker. A parameterised one is a per-section style override, and it beats trying to encode the whole arc in the style field:

Section scaffold

```
[Intro: sparse, atmospheric, no drums]
[Verse 1: dry close vocal, minimal arrangement]
[Pre-Chorus: building energy, risers]
[Chorus: full production, layered stacks]
[Bridge: stripped down, different energy]
[Outro: reverb tail]
[End]
```

02.2

- `[End]` is the cheapest fix for the trailing-audio artifact — always include it.
- Repeat the chorus *text* verbatim under each `[Chorus]` tag; that's what makes the melody repeat rather than drift.
- Tags are case-insensitive. Bracket syntax must be exact or the tag gets sung.
- Your existing techniques still stand: emotion-per-line, three-point duet reinforcement, open vowels for falsetto, `[Build-up]`/`[Drop]` pairing.

## Stage 03 — Sliders and the exclude field

Not in the KB at all, and the single largest untapped control surface. Suno treats 50 as the neutral position on each.

Style Influence

70–85

For a detailed prompt you actually want obeyed. Match the slider to the precision of the field — a careful prompt at Loose invites reinterpretation.

Weirdness

35–50

Stable without going generic. Raise it only when output feels bland *despite* accurate specs — not as a first move.

Audio Influence

55

Only appears with an upload. \~55 preserves the melody while re-rendering the atmosphere. Uploads of 30–60s work best; under 15s loops verbatim.

03.1

### Exclude Styles is a separate instruction layer

Negatives in the style field are unreliable; the Exclude field is parsed distinctly. Cap it at **five** exclusions — past that, generations come back thin and sparse. When style and audio influence are both in play, treat them as a balance rather than maxing both: tags-primary sits around 60–70 style / 30–40 audio.

03.2

### Change one variable per iteration

Word order is still your first corrective lever — move the failing descriptor to the front before rewriting anything. But with sliders in the picture, moving two things at once makes a generation uninterpretable. One change, then listen.

## Stage 03b — When the reference is worse than the target

A reference carries its flaws along with its virtues. If the vocal on your source render is thin, muffled or artifact-ridden, Audio Influence will faithfully reproduce that. There is no phrase that overrides it — "high quality vocals" is the same class of instruction as "wide dynamic range," asking against what the audio is actually delivering. Four levers do work, in rough order of effectiveness.

01

### Don't give it the bad vocal at all

Separate stems, upload the **instrumental only**, and let the vocal be generated fresh from the style field. The reference then contributes arrangement, groove and production — which is usually what you wanted from it — while vocal quality is decided entirely by the prompt. It completely decouples the two.

Stems do not count against download caps, which makes this cheaper than it sounds.

02

### Repair the reference before uploading it

The instinct is to ask the model to fix a bad input. Give it a better input instead. Artifact repair on AI-generated audio is what UNCHIRP and RX exist for, and a cleaned reference improves every generation made from it rather than one.

Inverting the problem this way is almost always cheaper than fighting it downstream.

03

### Clip away from the damage

You choose which 30–60 seconds the model hears. If the hook vocal is rough but a verse is clean, clip the verse. If what you want is the arrangement, clip an instrumental passage and the vocal never enters the reference at all. Most people clip from the start out of habit; the clip is a decision, and it is free.

04

### Shift the balance, then describe what's missing

Drop Audio Influence toward **40–55** and let Style Influence rise. At \~55 the documented behaviour is that melody is preserved while atmosphere is fully re-rendered — which is exactly this case: keep the tune, rebuild the sound.

Then describe the *specific perceptual quality* you want, not "quality" in the abstract. Name the axis the reference is failing on:

- thin or distant → `vocal forward and close, chest-forward, present and centred`
- muffled → `clear articulate diction, open and bright vocal`
- warbly or smeared → `clean natural vocal tone, steady and unwavering`
- brittle or harsh → `warm rounded vocal, smooth top end`

And put the defects themselves in **Exclude Styles**, where negatives get parsed as their own layer: `muffled vocals, artifact-heavy vocals, distorted vocal, robotic autotune`.

△

### What not to expect

No amount of prompt language makes the model exceed the quality ceiling of a reference it is being told to follow closely. If Audio Influence is high, the audio wins — that is what the slider means. The fix is upstream (a better or narrower reference) or sideways (less audio, more style), never a better adjective.

All of this is reasoning from documented slider behaviour plus practitioner findings. None of it has been tested on v6.

## Stage 04 — Repair, don't re-roll

04.1

A track that's 80% right is cheaper to inpaint than to regenerate, and re-rolling throws away the take you liked. Budget 2–5 inpaint attempts to get a transition smooth. Section editing lets you re-prompt one verse without touching the rest.

Personas remain worth the effort for complex vocal configurations — roughly 50% recurrence on a saved seed, which is far better than rebuilding a two-voice profile from scratch each time.

## Stage 05 — Getting it into Logic

05.1

- **WAV, desktop only.** The mobile app hands you MP3 regardless of tier.
- **Stems: up to 12, time-aligned**, and the whole set counts as one download against quota.
- **Studio export** (Premier) gives 32-bit/48kHz project files.
- **Download caps landed 3 Sep 2026:** 20/month on Pro, 60/month on Premier, unlimited with Studio. Worth knowing before a batch session.

Since the model limits and normalises dynamics at generation, the dynamic range you want is recovered downstream — stems into Logic, then your own compression and limiting. That's also where UNCHIRP and RX earn their place in the chain.

**All of the above is v5.5-era.** No bitrate, stem, WAV, mastering or Studio-compatibility specifics have been published for v6, and Suno changed its downloads policy and terms on 10 August 2026. Check your export path still works before planning a batch around it.

## Evidence ledger

Every claim above, graded by what's actually behind it — and whether it survived the v6 cutover. The middle column is the evidence as measured on v5.5. The right column is what that's worth today.

| Claim | Evidence (v5.5) | Status under v6 |
| --- | --- | --- |
| Use v6, not v6-wild, for fidelity | Official | Suno's own launch post: v6 is "reliable, precise"; wild is "less predictable" |
| All previous models retired | Official | Announced. No timeline given, no migration guidance published |
| v6-wild drifts tempo; v6 holds it | Tested here | Same prompt, both models, one variable. Drift is wild behaving as designed — don't hunt the prompt for it |
| v6 trained on different data entirely | Reported | A clean break — assume no v5.5 behaviour carries over by default |
| Natural language beats tag stacks | Tested n=50 blind | Likely holds — v6's own example prompts are conversational, but that's marketing copy, not a retest |
| Process terms ignored, perceptual terms work | Practitioner two datasets | Unverified — the reasoning is about how models read language, so it probably survives. Untested on v6 |
| Front-weighting: earliest terms dominate | Practitioner | Unverified — never measured even on v5.5; asserted, widely, and never tested |
| Production vocabulary is valid prompt material | Official glossary | Unverified — the glossary predates v6 and the training set changed |
| 1,000-char style / 5,000-char lyrics limits | Observed | Confirmed — unchanged in v6, read off the live composer's `maxlength`. Title field's cap appears removed |
| Set Variety to 0 for fidelity work | — | Official — v6 FAQ: "set to 0 to maintain full control" |
| Max Mode toggle improves quality | — | Contradicted — the FAQ positions it for length, Covers and drift, not fidelity. No on/off test published |
| Slider ranges (Style 70–85, Weirdness 35–50) | Practitioner | Unverified — Weirdness and Style Influence persist at 50 default; the sliders help article predates both new controls |
| Bracket metatags control structure | Practitioner | Confirmed — v6 parsed a whispered-vocal cue that existed only inside a bracketed section tag |
| Custom Models survive; no retraining | — | Official — auto-upgraded to v6. Personas survived too, but their v6 behaviour is undocumented |
| Extending an old track is safe | — | Caveated — originals untouched, but any new iteration runs on v6 and "may sound different" |
| v6 sounds better than v5.5 | — | No evidence — no controlled A/B exists. Reaction is split between "100,000,000× better" and "muffled and lifeless" |
| BPM lands within ±5 | Unsourced | Retired — one undata'd blog. Superseded: describe tempo, measure BPM from the reference instead |
| Italian tempo terms with BPM bands | Official | Unverified on v6 — the glossary predates it, but the terms are documented prompt vocabulary |
| "4–7 descriptors, longer turns to mud" | Untested | Unverified — was never tested on any model |
| Artist names filtered / unreliable | Practitioner | Now banned — Suno's CPO on the record via Bloomberg. Mechanism (reject vs strip) still undocumented |
| Uploaded audio is screened | — | Official, untested — Suno states safeguards screen uploads for unauthorised use. **Zero field reports in three days** |
| Downloads: 7 free / 20 Pro / 60 Premier per month | — | Official — effective 3 Sep, no rollover. Stems are exempt |
| Typing MAX MODE in the style field helps | Debunked | Still debunked — but v6 reportedly ships a real Max Mode *toggle*. Different thing. Use the switch |
| Premier = higher audio quality than Pro | Debunked | Unverified — v6 and v6-wild are both Pro/Premier; no quality claim made for either tier |
| Free tier capped at an older model | Official | Still true — free gets v6-mini, with no downloads and no commercial rights |
| Personas / Custom Models survive the cutover | — | No information — completely unaddressed by any source. The biggest gap, and the one with real downside |

## Three tests still worth running yourself

Down from six. Character limits, Custom Model survival and bracket-tag behaviour have all been settled by others since launch. These three remain load-bearing and unanswered by anyone.

01

### Do your own prior renders survive the new upload screening?

Suno states it has built safeguards to screen uploaded audio for unauthorised use. Three days on there are **zero field reports** — no complaints, no false-positive accounts, nothing. That silence is weak evidence of safety, not strong: it coincides with a free-generation promotion that pushed usage toward text prompts rather than reference uploads.

Your whole reference workflow depends on uploading your own Suno renders. Test one you have used before, deliberately, before committing a batch to it.

02

### Does a section edit actually preserve the rest?

Generate, edit one chorus by language, then null-test the exports in Logic — invert one, sum, listen. If the untouched sections cancel to silence, editing is surgical and belongs in Suno. If they don't, the track was re-rendered and comping stays in Logic. This decides where the rest of your finishing work happens, and nobody has published it.

03

### Is the artist-name ban a hard reject or a silent strip?

The ban is official; the mechanism isn't. A hard rejection you find out about immediately. A silent strip means a style field that looks fine and quietly lost a term — much worse, because you would spend generations chasing a sound the prompt no longer asks for. Also worth probing how broadly it matches: band names, producer names, "in the style of" constructions.

△

### And one methodological warning, from the only tester with a method

Take-to-take variance *within a single generation* can exceed the effect of a deliberate prompt change. So when testing any of the above, hold everything else byte-identical, drop Variety to 0, and change exactly one thing. Otherwise you are measuring noise and calling it a finding — which is how most of the claims this page debunks got started.

## Revised master template

Your formula, with MAX MODE dropped and the lyric-bleed guards applied. Order is unchanged — front-weighting is the part that still holds.

Template

```
[mood/atmosphere], [energy word], [feel adjective] [precise genre]
with [subdivision], [instrument one] and [instrument two],
[vocal character and delivery], [perceptual production words],
[genre classifier]
```

No BPM, no numeric range. Energy and tempo are separate words. The measured BPM of your reference render goes in the file's measurement block, not here.

Rebuilt for the track from earlier — same content, MAX MODE removed, "wide dynamic range" and "punchy transients" swapped for words that describe a sound rather than a process:

Can't Tell Me Nothing · rev. 2

```
Defiant and brooding, triumphant but weary, heavy and unhurried, slow-burning mid-tempo soul-sampling hip-hop with a half-time backbeat under rolling hi-hats, cavernous foghorn synth-brass stabs and booming 808 sub-bass, confident male rapper with a deliberate staccato syllable-punching flow loosening into a smoother rolling cadence, answered by a looped wordless soulful female vocal hook and gruff hype-man ad-libs on the chorus, sweeping cinematic string swells, warm analog compression, arena-sized reverb, wide stereo image, maximalist mid-2000s soul-sample rap
```

Reference measurement, for the file's metrics block and not the style field: **80 BPM, F minor** — cross-checked on two sources.

Run it at Style Influence 78, Weirdness 42, Variety 0. If the foghorn synth doesn't appear, move that phrase to position one and change nothing else.

Note what carries tempo here without a number: `heavy and unhurried` (energy), `slow-burning mid-tempo` (feel), `soul-sampling hip-hop` (genre band), `half-time backbeat under rolling hi-hats` (subdivision). Four independent constraints, and the model still has room to place the grid.

Compiled 1 Sep 2026 · revised 9 Sep for the v6 cutover · revised 12 Sep with the official v6 docs. Claims graded against Suno's own documentation first, independent practitioner testing second, and content-farm repetition not at all. Suno published its v6 help articles on 9 September and nothing since; the prompting-craft articles remain years stale. Re-check when a v6 prompting guide appears — that would supersede the method sections here.

[v6 FAQ](https://help.suno.com/en/articles/13924481) [What's new in v6](https://help.suno.com/en/articles/13924801) [Current models: v6](https://help.suno.com/en/articles/13924737) [Custom models](https://help.suno.com/en/articles/11362497) [Downloads & ToS changes](https://help.suno.com/en/articles/13614785) [Introducing v6](https://suno.com/blog/introducing-v6) [Release notes](https://suno.com/release-notes) [Day-one hands-on testing](https://hookgenius.app/learn/suno-v6-guide/) [Artist-name ban (CPO via Bloomberg)](https://dev.ua/en/news/suno-v6-1788958562) [v4.5 style instructions (still the newest)](https://help.suno.com/en/articles/5782849) [Music glossary](https://help.suno.com/en/articles/9010177) [Creative sliders](https://help.suno.com/en/articles/6141377) [WAV downloads](https://help.suno.com/en/articles/2479873) [TechCrunch on the training reset](https://techcrunch.com/2026/09/09/suno-replaces-its-ai-models-with-a-new-one-trained-on-licensed-music-as-copyright-suits-pile-up/) [Digital Music News](https://www.digitalmusicnews.com/2026/09/09/suno-v6-launch/) [Advanced Mode walkthrough](https://weraveyou.com/2026/09/suno-v6-models-features-editing-sampling-advanced-mode) [Prose vs. JSON study](https://suno-research.vercel.app/) [Style field testing](https://blakecrosley.com/blog/suno-style-field-style-influence)