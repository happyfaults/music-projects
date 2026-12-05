Fidelity Playbook · Suno v6

# The Signal Chain

What actually moves audio quality in Suno, ordered the way the signal flows — and which of the tricks in circulation survive a look at the evidence.

Updated **4 Dec 2026** Current model **v6** · use **v6**, not wild Style **1,000** · Lyrics **5,000** Tempo: **describe, don't pin** Variety **0** Artist names **never** (ban reported, unconfirmed)

At launch (9–12 Sep): the docs arrived, and four things were settled

Suno replaced its entire model line on **9 September 2026**. On the same day it published **four v6 help articles** — *What's new in v6*, a *v6 FAQ*, *Current Models: v6*, and updated Custom Models guidance. Nothing official on v6 prompting has appeared since (see the 4 Dec check below). That set is still the entire record on the model itself, and it answers more than the launch post did.

What it does *not* answer is prompting craft. The **Creative Sliders article was last edited 3 June 2025** and doesn't mention Variety or Max Mode at all. The **Simple Mode article dates to December 2025** and never mentions attachments. The **Model Timeline is gone** — replaced by a page listing only live models, so there is no longer an official version history. And the newest prompting guidance is still the **V4.5 article from 2 May 2025**.

As of 4 Dec **Suno has published no v6-versus-v5.5 comparison**, and this page cites no controlled one from anyone else. Early reaction is genuinely split — one Reddit user called the audio "100,000,000× better" than v5.5 (while rating it below v4.5 and v5), another called it "muffled, dull and strangely lifeless." Both are single unreplicated anecdotes pointing opposite ways (grade C). Quality direction is unestablished; treat anyone confident about it as guessing.

## What Suno has published since 12 Sep (checked 4 Dec 2026)

This pass used **Suno's own pages only**: release notes, help.suno.com, suno.com/v6 and the custom-models page. Third-party tests published since (blogs, newsletters, video write-ups) were read and deliberately left out; none is cited below.

**The headline is what did not happen.** The release notes from 17 Sep to 2 Dec carry **no v6 model change**, and Suno has still published **no v6 prompting guide**. The method sections of this page therefore stand as they were. The v6 FAQ now shows an "Edited" label with no date, so its wording below is as read on 4 Dec.

What did ship, by release-note date, filtered to what touches this workflow:

| Date | Release note | Why it matters here |
| --- | --- | --- |
| 1 Oct | **Speech (beta)**: a speech and its soundtrack created together | New input type; not part of the song workflow yet |
| 5 Oct | **Albums** | Library organisation only |
| 8 Oct | **Studio**: clip stretching, curved fades, downbeat detection | Splicing takes across generations can now be lined up inside Studio (Stage 05) |
| 15 Oct | **Collaboration**: shareable Workspaces (Pro/Premier); shareable custom models with 2x the inputs (Premier only) | Changes the custom-model picture (Stage 04) |
| 28 Oct | **Suno MCP (beta)**: connects Suno to Claude, ChatGPT and Claude Code; songs use your credits | An agent could generate directly; untested here |
| 29 Oct | **Studio**: clip settings sidebar, auto-stretch, fine pitch, grid | More Stage 05 splicing tools |
| 17 Nov | **Visuals**: video and lyric videos | Not audio |

Also listed but not relevant: Studio MIDI (17 Sep), iOS updates (23 Oct), Daily Song Challenge (6 Nov), holiday remixes (2 Dec).

One official line bears on prompting, from suno.com/v6: *"More direction creates better songs."* It is marketing copy, but it points the same way as Stage 01: a detailed field beats a terse one.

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

Corroborating this from the other direction: as read on 12 Sep, the v6 FAQ positioned the **Max Mode** toggle for consistency and for tracks that *drift halfway through*. The FAQ as read on 4 Dec words it differently, around longer songs and covers (see below). Either way, switching to v6 is free and worked.

△

### The training data is a clean break

Suno told TechCrunch v6 is *not* trained on the data behind previous versions — a genuine reset rather than a licensing wrapper over the same weights, following settlements and partnerships with Warner Music Group, BMG and Believe. Practically: assume nothing about v6 behaviour carries over from v5.5 experience. A model retrained from different material can have different priors about genre words, artist names, and production vocabulary.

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

The v6 FAQ is unambiguous. As read on 4 Dec, it says Variety is designed to *"introduce variety in your outputs by adjusting and updating your style prompts,"* and to set it to 0 for full control. Suno's own instruction — zero it to keep control of your text — is the single most actionable setting to come out of the launch.

The 4 Dec wording settles a question this page left open: Suno itself now says Variety **updates your style prompt**. That is the official version of the hands-on report below. Whether the rewrite makes prompts "shorter and weaker," as one outlet claimed, is still unsourced; zeroing it is right under either reading. The Creative Sliders help article still doesn't document Variety at all.

✓

### Max Mode: for long songs and covers

As read on 12 Sep, the v6 FAQ positioned the Max Mode toggle as an *optional paid feature* for **longer tracks, Covers, style transfers and consistency**. As read on 4 Dec, the FAQ says to use it *"when you want v6 to spend more on getting it right,"* names **songs longer than two minutes and covers**, and says it costs more credits without a figure.

"Getting it right" is vaguer than the old wording and could be read as a quality claim. It is not a measured one: no controlled on/off comparison has been published by Suno or anyone else. Practically: try it on long tracks and covers, judge by ear, and don't expect it to rescue a short track. Typing `MAX MODE` into the style field is still a different thing and still does nothing.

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

The v6 FAQ confirms Custom Models *"automatically get upgraded so that v6 powers your model moving forward"* — **no retraining needed**. Old generations stay playable, shareable and downloadable, with original files unchanged.

**The catch that matters for a back catalogue:** extending, remixing or editing an old track now runs that new iteration through v6. Suno's own wording is that results *"may sound different from the original generation."* The 4 Dec FAQ confirms you can keep working on songs made with older models, and that new outputs use v6. Your finished v5.5 files are safe; anything you build *onto* them is a v6 continuation.

**Custom models, as of 4 Dec.** The custom-models page allows up to **three at a time** on Pro and Premier, and says they are private and *"can't be shared, published or selected by other creators."* The 15 Oct release note added **shareable custom models for collaborators, Premier only**, with 2x the inputs. Read together, the likely reading is: shareable with collaborators you invite, not with the public. That reconciliation is inference; the two pages don't reference each other.

**Personas became Voices.** The Voices FAQ says the **Voices button has replaced Personas**, and that **Style Personas are still available inside the Voices menu**. Voices (record your own voice once, use it on any song) reached iOS and Android on 7 Aug and is available to try on free plans. Two cautions: the Voices FAQ tells you to select **v5.5** and says other models don't support the new Voices feature, and it doesn't mention v6. That page may simply predate v6, or Voices may still run on v5.5. Neither page says how Style Personas behave under v6.

✓

### Downloads are now the bottleneck, not credits

Effective 3 September: **Free 7 lifetime · Pro 20/month · Premier 60/month**, no rollover. Pro also gets 2,500 credits — roughly 500 generations. So the great majority of what you can generate can only ever be a draft.

This inverts the usual optimisation. Iteration is cheap; *selection* is the scarce resource.

**Correction (4 Dec):** an earlier revision said stems don't count against the cap. The downloads FAQ says all stems from a song are **part of that song's single download**. So stems cost one download per song, the same as the mix: not nothing, and not extra on top of the mix. Studio downloads are unlimited.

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

The only genuine first-hand account found so far generated across all three v6 models and recommends keeping the new **Variety** control *off*, reporting that it rewrites your style prompt. One person's experience, but it is someone who actually used it — and a control that rewrites your carefully ordered field is worth knowing about before it does. As of 4 Dec the v6 FAQ confirms the rewrite in Suno's own words.

Rollout was staggered, so access may be inconsistent for a while.

## Three corrections to the existing KB

These overturn or narrow entries in `suno_prompts`. They were established on v5.5; the reasoning behind each is about sourcing and evidence rather than model internals, so it survives the cutover even where the measurements don't.

### MAX MODE does not hold up

style_technique_02_max_mode — "quality signal that primes Suno toward higher-fidelity generation"

**Grade D for the claim; C for the test against it (4 Dec).** The claim traces to a single Reddit post whose URL and date could not be found, then one non-blind YouTube test with n≈2 and no seed control. That test's own falsification check failed: swapping `MAX` to `MIN` did not degrade the output. Independent tag-compliance work puts the whole family of bracketed pseudo-parameters (`[Reverb: 30%]`, `[Compression: Medium]`) at zero compliance. Nothing on help.suno.com, the blog, or release notes mentions it.

A real "Max Mode" toggle did briefly exist in v4 beta and was pulled — that's the kernel of truth the myth grew around. Keeping the words costs you nothing but a few characters of a front-weighted field, which is the most expensive real estate in the prompt. **Spend those characters on a descriptor instead.**

### Stop pinning a BPM number — describe the tempo instead

style_technique_06 — "\[tempo adjective\] \[genre\] at \[BPM\] BPM… lands within approximately ±5 BPM"

The ±5 figure came from one blog with no experiment behind it, and the whole formula solves the wrong problem. A pinned number buys precision you rarely need and spends flexibility you usually want. **The genre word already carries tempo** — with no number, Suno falls back to the typical range for whatever you named, so `uptempo trap` and `uptempo boom-bap` land in completely different places. Getting the genre precise is what buys accuracy while leaving the number free.

**Never use a numeric range** — `90-100 BPM` is worse than nothing. There's no evidence Suno interpolates between two figures, and digits are exactly the token type that can end up sung.

The measured BPM still belongs in the file — as a *measurement* in the reference block, not as an instruction in the style field. It's how you check what came back, and it's what makes splicing across generations line up.

### Artist names: reportedly banned, not confirmed by Suno

Previously filed as "unreliable, may be filtered" — practitioner-grade

**Regraded 4 Dec (grade D).** Earlier revisions said Suno's Chief Product Officer confirmed the ban on the record via Bloomberg. The cited page (dev.ua) does not say that: it states the ban as its own headline and quotes the CPO only on royalties. The Bloomberg original could not be read (blocked), and **no Suno page mentions artist names in prompts** (v6 FAQ, What's new in v6, suno.com/v6, the launch post and a help-centre search, all checked 4 Dec). A ban is plausible given the Warner, BMG and Believe deals, but it is unconfirmed.

The repo's rule stays: no artist names in any field. It never depended on the ban; describing the sound was already the better prompt.

The *mechanism*, if there is a ban, is undocumented — nobody has established whether a name is hard-rejected, silently stripped, or soft-filtered, nor how broadly it matches: band names, producer names, "in the style of" constructions. Worth testing early if you have style fields carrying them.

Practically this changes nothing about method. Describing the sound instead of naming the artist was already the better prompt; it is now the only one.

### Premier buys no extra audio fidelity

(not yet in KB)

Pro and Premier ran the identical v5.5 model. Suno's pricing page made no audio-quality claim for Premier — it bought credits, Studio, a third stem-split mode, and download headroom. The one genuine fidelity gap was **Free vs paid**, and it was a model gap.

**Under v6 the shape holds but the names changed:** v6 and v6-wild are both Pro/Premier, free gets v6-mini, and no quality claim is made for one paid tier over the other. Free is still the real cliff — v6-mini carries no downloads and no commercial rights. The mobile-app MP3 trap is unverified on v6; assume it persists until you check.

## Stage 01 — The style field

1,000 characters on v4.5/v5/v5.5, front-weighted. This is where most of the fidelity is won or lost.

01.1

### Natural language beats tag stacks — some data, weaker than it looked

The one published experiment (n=50, structured JSON vs. natural prose for the same concept) put natural language ahead by \~23% overall, +37% on rhythmic coherence, +36% on style accuracy, and found **machine-formatted prompts leaked into the sung lyrics 36% of the time versus 4%**. Suno's own v4.5 docs point the same way — "your instructions can now include a more conversational prompt."

**Regraded 4 Dec: grade C.** The study ran on Suno V5, not v6. It was scored by one person; the page claims blind scoring but also says there was no blind inter-rater testing. Its own per-dimension averages imply about +28%, not the stated +23%, and it calls n=50 too small for significance claims. Treat the direction as plausible and the numbers as soft.

The direction still supports the KB's core rule. It also means the popular "4–7 descriptors, keep it terse" advice is asserted, never tested, and points the opposite way from Suno's own guidance.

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

Only appears with an upload. \~55 preserves the melody while re-rendering the atmosphere; uploads of 30–60s work best; under 15s loops verbatim. **Grade D (4 Dec): no origin found for any of these three.** Suno's help pages give upload length limits only, no best length.

03.1

### Exclude Styles is a separate instruction layer

Negatives in the style field are unreliable; the Exclude field is parsed distinctly. Cap it at **five** exclusions — past that, generations come back thin and sparse. **Grade D (4 Dec): no origin found for the number five or for "thin"**, and Suno documents no limit. The repo keeps five as a conservative house rule, not as evidence. When style and audio influence are both in play, treat them as a balance rather than maxing both: tags-primary sits around 60–70 style / 30–40 audio.

03.2

### Change one variable per iteration

Word order is still your first corrective lever — move the failing descriptor to the front before rewriting anything. But with sliders in the picture, moving two things at once makes a generation uninterpretable. One change, then listen.

## Stage 03b — When the reference is worse than the target

A reference carries its flaws along with its virtues. If the vocal on your source render is thin, muffled or artifact-ridden, Audio Influence will faithfully reproduce that. There is no phrase that overrides it — "high quality vocals" is the same class of instruction as "wide dynamic range," asking against what the audio is actually delivering. Four levers do work, in rough order of effectiveness.

01

### Don't give it the bad vocal at all

Separate stems, upload the **instrumental only**, and let the vocal be generated fresh from the style field. The reference then contributes arrangement, groove and production — which is usually what you wanted from it — while vocal quality is decided entirely by the prompt. It completely decouples the two.

Stems come with the song's single download (downloads FAQ), so the instrumental stem costs no more than the mix would.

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

Personas (now **Style Personas**, inside the Voices menu) were worth the effort for complex vocal configurations on v5.5 — roughly 50% recurrence on a saved seed (**grade D, 4 Dec: no origin found**), which is far better than rebuilding a two-voice profile from scratch each time. That figure is v5.5 practitioner data; nothing official says how they behave on v6.

suno.com/v6 now says you can select any section to refine *"while keeping the rest of the song consistent."* "Consistent" is not "identical": the null test below is still the only way to know.

## Stage 05 — Getting it into Logic

05.1

- **WAV, desktop only.** The mobile app hands you MP3 regardless of tier.
- **Stems: up to 12, time-aligned**, and the whole set counts as one download against quota.
- **Studio export** (Premier) gives 32-bit/48kHz project files.
- **Download caps landed 3 Sep 2026:** 20/month on Pro, 60/month on Premier, unlimited with Studio. Worth knowing before a batch session.
- **Studio splicing tools (Oct 2026 release notes):** clip stretching, auto-stretch, downbeat detection, fine pitch, a grid and curved fades. Takes from different generations can now be aligned inside Studio before export, which is what the measured BPM in each prompt doc is for. Logic stays the place for dynamics.

Since the model limits and normalises dynamics at generation, the dynamic range you want is recovered downstream — stems into Logic, then your own compression and limiting. That's also where UNCHIRP and RX earn their place in the chain.

**All of the above is v5.5-era.** No bitrate, stem, WAV, mastering or Studio-compatibility specifics have been published for v6, and Suno changed its downloads policy and terms on 10 August 2026. Check your export path still works before planning a batch around it.

## Evidence ledger

Every claim above, graded by what's actually behind it — and whether it survived the v6 cutover. The middle column is the evidence as measured on v5.5. The right column is what that's worth today.

| Claim | Evidence (v5.5) | Status under v6 |
| --- | --- | --- |
| Use v6, not v6-wild, for fidelity | Official | Suno's own launch post: v6 is "reliable, precise"; wild is "less predictable" |
| All previous models retired | Official | Announced. No timeline given, no migration guidance published |
| v6-wild drifts tempo; v6 holds it | Tested here | Same prompt, both models, one variable. Drift is wild behaving as designed — don't hunt the prompt for it |
| v6 trained on different data entirely | Company statement to TechCrunch (grade B) | A clean break — assume no v5.5 behaviour carries over by default |
| Natural language beats tag stacks | One study on V5, single rater (grade C) | Likely holds — v6's own example prompts are conversational, but that's marketing copy, not a retest |
| Process terms ignored, perceptual terms work | Practitioner two datasets | Unverified — the reasoning is about how models read language, so it probably survives. Untested on v6 |
| Front-weighting: earliest terms dominate | Practitioner | Unverified — never measured even on v5.5; asserted, widely, and never tested |
| Production vocabulary is valid prompt material | Official glossary | Unverified — the glossary predates v6 and the training set changed |
| 1,000-char style / 5,000-char lyrics limits | Observed | Confirmed — unchanged in v6, read off the live composer's `maxlength`. Title field's cap appears removed |
| Set Variety to 0 for fidelity work | — | Official — v6 FAQ: zero it for full control. As of 4 Dec the FAQ also says Variety adjusts and updates your style prompt |
| Max Mode toggle improves quality | — | Unestablished — 4 Dec FAQ: "spend more on getting it right", for songs over two minutes and covers, more credits. No on/off test published |
| Slider ranges (Style 70–85, Weirdness 35–50) | Practitioner | Unverified — Weirdness and Style Influence persist at 50 default; the sliders help article predates both new controls |
| Bracket metatags control structure | Practitioner | Confirmed — v6 parsed a whispered-vocal cue that existed only inside a bracketed section tag |
| Custom Models survive; no retraining | — | Official — auto-upgraded to v6; up to three at a time; shareable with collaborators on Premier since 15 Oct |
| Personas survive | — | Official, changed — the Voices button replaced Personas; Style Personas live in the Voices menu. v6 behaviour undocumented; the Voices FAQ still says to select v5.5 |
| Extending an old track is safe | — | Caveated — originals untouched, older songs can still be worked on, but any new iteration runs on v6 and "may sound different" |
| A section edit leaves the rest identical | — | Unestablished — suno.com/v6 says the rest stays "consistent", not identical. No null test published |
| v6 sounds better than v5.5 | — | No evidence — no controlled A/B exists. Reaction is split between "100,000,000× better" (than v5.5) and "muffled and lifeless": single Reddit users, grade C |
| BPM lands within ±5 | Unsourced | Retired — one undata'd blog. Superseded: describe tempo, measure BPM from the reference instead |
| Italian tempo terms with BPM bands | Official | Unverified on v6 — the glossary predates it, but the terms are documented prompt vocabulary |
| "4–7 descriptors, longer turns to mud" | Untested | Unverified — was never tested on any model |
| Artist names filtered / unreliable | Practitioner | Reported banned, unconfirmed (grade D) — the cited page does not attribute the ban to Suno; no Suno page mentions it. Leave names out regardless |
| Uploaded audio is screened | — | Official, untested — Suno states safeguards screen uploads for unauthorised use. No official word since on how screening treats your own renders |
| Downloads: 7 free lifetime / 20 Pro / 60 Premier per month | — | Official — effective 3 Sep, no rollover. **Corrected 4 Dec:** stems are part of the song's single download, not exempt |
| No v6 model change since launch | — | Official — release notes 17 Sep to 2 Dec list none; no v6 prompting guide published |
| Typing MAX MODE in the style field helps | Debunked | Still debunked — but v6 reportedly ships a real Max Mode *toggle*. Different thing. Use the switch |
| Premier = higher audio quality than Pro | Debunked | Unverified — v6 and v6-wild are both Pro/Premier; no quality claim made for either tier |
| Free tier capped at an older model | Official | Still true — free gets v6-mini, with no downloads and no commercial rights |

## Third-party sources, graded

Graded **4 Dec 2026** with [docs/source-grading.md](source-grading.md): Official > A > B > C > D. Every third-party citation is re-graded each time this page is re-researched. No third-party source here reaches A. Reddit refused automated fetches, so reply counts and poster history could not be taken for the Reddit-origin claims; corroboration there is "not measured", not zero.

| Source | Claim it supports here | Type, provenance | Method, model | Independence, reputation | Grade |
| --- | --- | --- | --- | --- | --- |
| [TechCrunch](https://techcrunch.com/2026/09/09/suno-replaces-its-ai-models-with-a-new-one-trained-on-licensed-music-as-copyright-suits-pile-up/), 9 Sep | v6 not trained on the data behind earlier models | Press, first-hand: company statement and a CPO interview | n/a (reports what was said) | Independent; named author | **B** |
| [Digital Music News](https://www.digitalmusicnews.com/2026/09/09/suno-v6-launch/), 9 Sep | Launch facts: three models, licensed inputs | Press, first-hand: company statement, a label-CEO email it calls authentic | n/a | Independent; named author | **B** for launch facts; only partial support for the training reset |
| [weraveyou](https://weraveyou.com/2026/09/suno-v6-models-features-editing-sampling-advanced-mode), 9 Sep | Max Mode toggle, Variety, slider defaults | Press, secondhand report of the launch | None | Affiliate links (unrelated to the claim); byline only | **C**, now superseded by the v6 FAQ |
| [HookGenius v6 guide](https://hookgenius.app/learn/suno-v6-guide/), updated 22 Oct and 25 Nov | Variety rewrites the style prompt; set it off | Vendor, first-hand | Stored vs pasted style text, 30 and 54 takes; not blind; v6 | Sells a prompt product and a guide (−1); no author named | **C**; agrees with the v6 FAQ, which now says the same officially |
| [Prose vs. JSON study](https://suno-research.vercel.app/), Feb 2026 | Natural language beats tag lists; lyric leakage 36% vs 4% | Individual researcher, first-hand | n=50, one rater, blinding claim contradicted, +23% doesn't match its table; **Suno V5** | Not affiliated, no product | **C** |
| [Blake Crosley, style field](https://blakecrosley.com/blog/suno-style-field-style-influence), 4 Aug | How Style Influence behaves | Practitioner, first-hand | Informal; model not named; **pre-v6** | No Suno product; no Suno expertise claimed | **C** for v5.5-era behaviour; nothing for v6 |
| [dev.ua](https://dev.ua/en/news/suno-v6-1788958562), 9 Sep | Artist names banned, per the CPO via Bloomberg | Press rewrite of Bloomberg | n/a | Page does **not** attribute the ban to the CPO; Bloomberg original blocked (403) | **D**: misattributed in earlier revisions |
| Reddit post, poster "Crow Magnus" (URL not found) | MAX MODE tags improve fidelity | Forum, first-hand assertion | None | Not measured (Reddit blocked) | **D**; the one test of it (YouTube, n≈2, non-blind) found MIN no worse: **C** against |
| Reddit, r/SunoAI launch threads (reported by eesel.ai and MusicRadar) | "100,000,000× better" than v5.5; "muffled, dull and strangely lifeless" | Forum, first-hand opinions, quoted by press | None | Not measured (Reddit blocked) | **C** each, single users |
| No origin found | Personas recur about 50% on a saved seed | — | — | — | **D** |
| No origin found | Uploads of 30–60 s best; under 15 s loops; Audio Influence 55 keeps the melody | — | — | — | **D**; Suno gives length limits only |
| No origin found | More than five exclusions makes output thin | — | — | — | **D**; Suno documents no limit |

## Three tests still worth running yourself

Down from six. Character limits, Custom Model survival and bracket-tag behaviour have all been settled by others since launch. These three remain load-bearing and unanswered by anyone.

01

### Do your own prior renders survive the new upload screening?

Suno states it has built safeguards to screen uploaded audio for unauthorised use. As of 4 Dec Suno has published nothing on how that screening treats your own prior renders. Unofficial reports of upload rejections exist; they were left out of this revision because none is from a source this page trusts, and that is exactly why a test of your own is worth more than any of them.

Your whole reference workflow depends on uploading your own Suno renders. Test one you have used before, deliberately, before committing a batch to it.

02

### Does a section edit actually preserve the rest?

Generate, edit one chorus by language, then null-test the exports in Logic — invert one, sum, listen. If the untouched sections cancel to silence, editing is surgical and belongs in Suno. If they don't, the track was re-rendered and comping stays in Logic. This decides where the rest of your finishing work happens, and nobody has published it.

03

### Is there an artist-name ban, and is it a hard reject or a silent strip?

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

Compiled 1 Sep 2026 · revised 9 Sep for the v6 cutover · revised 12 Sep with the official v6 docs · revised 4 Dec from Suno's own pages only. Claims graded against Suno's own documentation first, independent practitioner testing second, and content-farm repetition not at all. As of 4 Dec Suno has published no v6 prompting guide and no v6 model change; the prompting-craft articles remain years stale. Re-check when a v6 prompting guide appears — that would supersede the method sections here.

**Official sources (Suno):** [v6 FAQ](https://help.suno.com/en/articles/13924481) [suno.com/v6](https://suno.com/v6) [Custom models page](https://suno.com/custom-models) [Voices FAQ](https://help.suno.com/en/articles/11362433) [What are Personas?](https://help.suno.com/en/articles/3484161) [Release notes](https://suno.com/release-notes) [Downloads & ToS changes](https://help.suno.com/en/articles/13614785) — all read 4 Dec 2026.

**Cited in earlier revisions, not re-checked on 4 Dec.** Suno's own pages first, then third-party sources, which are kept for history and carry less weight than anything above:

[What's new in v6](https://help.suno.com/en/articles/13924801) [Current models: v6](https://help.suno.com/en/articles/13924737) [Custom models](https://help.suno.com/en/articles/11362497) [Introducing v6](https://suno.com/blog/introducing-v6) [HookGenius v6 guide (vendor, grade C)](https://hookgenius.app/learn/suno-v6-guide/) [Artist-name ban report (dev.ua, grade D)](https://dev.ua/en/news/suno-v6-1788958562) [v4.5 style instructions (still the newest)](https://help.suno.com/en/articles/5782849) [Music glossary](https://help.suno.com/en/articles/9010177) [Creative sliders](https://help.suno.com/en/articles/6141377) [WAV downloads](https://help.suno.com/en/articles/2479873) [TechCrunch on the training reset (grade B)](https://techcrunch.com/2026/09/09/suno-replaces-its-ai-models-with-a-new-one-trained-on-licensed-music-as-copyright-suits-pile-up/) [Digital Music News (grade B)](https://www.digitalmusicnews.com/2026/09/09/suno-v6-launch/) [Advanced Mode walkthrough (grade C)](https://weraveyou.com/2026/09/suno-v6-models-features-editing-sampling-advanced-mode) [Prose vs. JSON study (grade C)](https://suno-research.vercel.app/) [Style field testing (grade C)](https://blakecrosley.com/blog/suno-style-field-style-influence)