# Porchelain — v2 (signal chain: quality, fidelity, realism)

Built from `Porchelain-1.md` (left unchanged) against the Suno Signal Chain playbook. Checked 2 Nov 2026: Suno hasn't published a v6 prompting guide since the playbook's last revision, so its method stands.

## Audience Influence Reference
None yet. There's no render of this song, so this is set up for a text-only generation. When you have a keeper, measure it and log it under Targets.

## Style of Music field
Two versions, carried over from v1's two. Same lyrics field for both. Run one per generation.

### Version 1 — late-night seduction
Sultry and hypnotic, late-night seduction, tight restrained energy, strutting uptempo futuristic electro R&B with a syncopated stop-start groove, stuttering staccato trance synth chords chopped by sudden silences, crisp human beatbox over clicky 808 percussion, smooth light male tenor in airy breathy falsetto soaring and gliding up into head voice, stacked falsetto harmonies and playful ad-libs, a smooth confident Southern rap verse, sultry breathy female lead on the bridge with intimate whispered replies, close-mic'd vocals crisp and upfront with audible breaths, glossy polished mid-2000s production, warm analog compression, deep round sub-bass, bright crisp high end, wide stereo image, futuristic pop

### Version 2 — club
Hypnotic and late-night, restrained in the verses and explosive on the drops, bouncing uptempo futuristic club R&B with a syncopated stop-start groove, stuttering staccato trance synth chords chopped by sudden silences, crisp human beatbox over punchy clicky 808s, smooth light male tenor in airy breathy falsetto soaring and gliding into head voice, stacked falsetto harmonies and catchy ad-libs, a confident Southern bounce rap verse, sultry female lead on the bridge with whispered replies, short chantable hooks, close-mic'd vocals crisp and upfront with audible breaths, glossy polished mid-2000s production, warm analog compression, deep round sub-bass, bright crisp high end, wide stereo image, electro R&B, futuristic pop

## Exclude Styles field
baritone lead vocal, chest belting, muffled vocals, robotic autotune, four-on-the-floor house beat

## Sliders

**Model: v6, not v6-wild** (wild drifts tempo). **Variety 0.**

Style Influence **78** · Weirdness **40** · Variety **0**

- Weirdness 40 is mid-band: the stop-start production wants some character, but realism is the goal. If the falsetto comes back synthetic or warbly, drop it to 35.
- **Vocal Gender (More Options): leave unset.** The bridge and the whispers are female; forcing Male risks cutting her out.
- **Max Mode toggle** (the app switch, never words in the field): the v6 FAQ positions it for longer tracks and for tracks that drift halfway through. This arrangement runs long, so turn it on if the falsetto or the groove wanders in the second half. It costs extra and isn't a quality switch.

## Targets from v1
For checking renders, not for the style field.

| | v1 asked for | How v2 asks for it |
|---|---|---|
| Tempo | 121 BPM (Version 1), 124 BPM (Version 2) | "strutting uptempo" / "bouncing uptempo" + a club-tempo genre + "syncopated stop-start groove". No number |
| Key | E minor | not in the field. Check renders |
| Production | "Timbaland-era" / "Timbaland-meets-club" | stop-start groove, beatbox over clicky 808s, stuttering synth chords chopped by silences, glossy mid-2000s production |

Measure each keeper's tempo and key and log them here. That's how you check what came back, and it's what lines up splices across generations.

## If a render misses
One change per generation, then listen.

| Symptom | Change only this |
|---|---|
| Lead comes back in chest voice or baritone | move "smooth light male tenor in airy breathy falsetto…" to the front of the field |
| Lands slow, like mid-tempo R&B | move the "uptempo … R&B with a syncopated stop-start groove" phrase to the front |
| Four-on-the-floor house or trance beat | "trance" is the likely pull. Change "trance synth chords" to "glassy synth chords" |
| Bridge isn't female | don't re-roll. Section-edit: "Change the bridge so it's sung by a sultry breathy female voice" |
| A tag gets sung | check the bracket is exact and on its own line |
| Good take, rough transition | inpaint the transition (budget 2–5 tries) rather than regenerate |

- One v6 guide (roo.beehiiv, 27 Sep) says v6 respects typed BPM. Its evidence is an audit of public prompts, not a test, and the playbook says describe, don't pin. To settle it, add "121 BPM" to Version 1 as the only change and compare.
- If a falsetto take lands, save it as a Persona (around 50% recurrence).
- Finish from stems in Logic; stems don't count against the download cap.

## What changed from v1

### Style field
- **MAX MODE removed** from both versions. Typed into the field it does nothing; the real lever is the app toggle.
- **"Timbaland-era" translated.** Artist and producer names are banned from v6 prompts and may be stripped silently. It's now described by what it contributes: syncopated stop-start groove, beatbox over clicky 808s, stuttering synth chords chopped by silences, glossy mid-2000s production.
- **BPM and key moved out** to the Targets table. Tempo is now a feel word + genre + groove. Energy ("tight restrained", "restrained in the verses and explosive on the drops") is its own phrase so it isn't read as speed.
- **Sentences became comma fragments**, and "+" and "×" became commas, to guard against lyric bleed.
- **Hype removed:** "Built for TikTok… lip-sync moments", "addictive", "slap hard". "Short chantable hooks" stays as a description.
- **Southern hip hop moved** from the genre list onto the rap verse, so it shapes verse 2 without slowing the whole track.
- **Fidelity and realism added:** close-mic'd vocals crisp and upfront with audible breaths, warm analog compression, deep round sub-bass, bright crisp high end, wide stereo image. No "wide dynamic range": recover that from stems in Logic.
- **The female voice is named in three places:** style field, performer note, section tags.

### Exclude Styles field
- **New, five items** (past five, output tends to come back thin). Baritone and chest belting protect the falsetto lead; muffled vocals and robotic autotune protect realism; four-on-the-floor house protects the stop-start groove, which "club" and "trance" could pull toward.

### Lyrics field
- **Three tags were glued to the line before them** ("…turns to fire[Pre-Chorus", "…rip you in two[Verse 2", "…porcelain[Post-Chorus Hook]"). Each is now on its own line.
- **`([Female] Then do it)` put a tag inside parentheses**, which risks "Female" being sung and the reply landing in the male voice. Now `[Female whisper]` on its own line, then `(Then do it)`. Same for "Prove it" and "Inside".
- **Every section tag is pipe-delimited with performance cues**, the form v6 has been seen reading. The bare second-half `[Pre-Chorus]`, `[Chorus]` and `[Post-Chorus Hook]` now carry the same cues as the first half, so the melody repeats.
- **Non-musical tag words removed:** "instant hook", "pure club hook", "TikTok gold", "maximum replay value".
- **`[Hook Drop]` became `[Drop]`**, paired with the `[Break]` before it.
- **Performer note added** at the top; **`[End]` added** at the bottom.
- **Lyrics untouched** apart from straight apostrophes and three-dot ellipses.

---

## Lyrics field
Paste everything below the line.
Style V1: 711 characters · Style V2: 729 (limit 1,000) · Exclude: 98 · Lyrics field: 4,918 (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Male lead: smooth light tenor in airy breathy falsetto, gliding into head voice, close-mic'd and dry, natural, audible breaths. The same male voice speaks the intro and raps the second verse. Female voice: sultry and breathy, leads the bridge and whispers the short replies.]

[Cold Open | chopped stuttering male vocal chant, hard beatbox kick]
Rip you in, rip you in, rip you in two
Halo for the world, horns just for you
Rip you in, rip you in, rip you in two
Halo for the world, horns just for you

[Intro | spoken male voice, low and intimate, over rolling beatbox]
Shh... come closer
You don't even know what you do to me
You get me high, pull me closer to God
Then He sees right through me...
And I fall back down to my knees
(Both of me love you... listen)

[Verse 1 | breathy male falsetto, close and intimate, bouncing groove]
I hold you like a candle, hands around the flame
Keep the wind off you, never let it fade
That little laugh you do, that snort before you smile
I'd fight the whole world just to hear it one more time
Nobody gets to hurt you, not on my watch
Barefoot on broken glass, baby I'd never stop
But then you whisper goodnight
And the candle turns to fire

[Pre-Chorus | rising male falsetto, stacked harmonies, building energy]
I been dry for days, you're the rain I need
Been a good boy way too long, it's killin' me
Angel in me's sleepin' now
Somethin' hungry's wide awake

[Chorus | high soaring male falsetto, layered harmonies, full beat, staccato synth stabs]
Porcelain, porcelain
Look so innocent but you're straight fire
Porcelain, porcelain
You want it just as bad, I see it in your eyes
Hands on the window, ain't nobody sleepin' tonight
Lose my manners all over you, all night
Three days in the desert, you're my holy water
Porcelain (ooh), porcelain

[Post-Chorus | playful male falsetto, call-and-response ad-libs, staccato synth stabs]
No one can hurt you (nobody, nobody)
I'd die to keep you whole (whole)
But when you dance with those hips (uh-oh)
I lose control (whoa-oh)

[Break | sudden full stop, silence]

[Drop | chopped stuttering male vocal chant, hard beatbox kick, full beat slams back in]
I just wanna rip you in two
Rip you in, rip you in, rip you in two
Halo for the world, horns just for you
Rip you in, rip you in, rip you in two

[Verse 2 | male rap, smooth confident Southern bounce flow, dry close vocal]
Yeah, wifey frequency, check the backseat twice
Text me when you home, every single night
Warm the passenger side, put your song on
Fight your demons then I tuck the blanket on
Pancakes Sunday mornin', pull your chair out
Hold your hair back when you're sick, I'm always there
Hold your bag while you shop, I'm down for it all
Ride or die, catch you every time you fall
But when you stretch in my T-shirt half asleep
That halo's slippin' off, it's gettin' hard to keep
Kiss you on the forehead, tryna be a saint
But the way you look at me... girl I can't

[Pre-Chorus | male falsetto returns, rising, stacked harmonies, building energy]
I been dry for days, you're the rain I need
Been a good boy way too long, it's killin' me
Angel in me's sleepin' now
Somethin' hungry's wide awake

[Chorus | high soaring male falsetto, layered harmonies, full beat, staccato synth stabs]
Porcelain, porcelain
Look so innocent but you're straight fire
Porcelain, porcelain
You want it just as bad, I see it in your eyes
Hands on the window, ain't nobody sleepin' tonight
Lose my manners all over you, all night
Three days in the desert, you're my holy water
Porcelain (ooh), porcelain

[Post-Chorus | playful male falsetto, call-and-response ad-libs, staccato synth stabs]
No one can hurt you (nobody, nobody)
I'd die to keep you whole (whole)
But when you dance with those hips (uh-oh)
I lose control (whoa-oh)

[Break | sudden full stop, silence]

[Drop | chopped stuttering male vocal chant, hard beatbox kick, sultry female whispered replies]
I just wanna rip you in two
([Female whisper] Then do it)
Rip you in, rip you in, rip you in two
Halo for the world, horns just for you

([Female whisper] Prove it)
Rip you in, rip you in, rip you in two

[Bridge | Female — sultry, breathy and low, beat drops out to beatbox only]
You think I'm your angel, so innocent, so sweet ([Male] oh really?)
But I been cravin' you the same way you need me
You keep callin' me your porcelain ([Male] porcelain)
Baby I'm the one on fire
I'm the beast and you're the beauty ([Male] uh-oh)
I like the way you do me
Take me whole (take me whole)
Split me in two (in two)
Need you inside...
(Inside...)

[Outro | male falsetto fading out, stuttering synths, female whispered replies, reverb tail]
Porcelain... ([Male] I'll keep you safe)
Porcelain... ([Male] I'll keep you up all night)
Look so sweet but you're fire
Baby let me in
[Male]Rip you in, rip you in, rip you in two
([Female whisper] Then do it)
Halo for the world... horns just for you
([Female whisper] Prove it)
[Male]Rip you in, rip you in... rip you in two

[End]

