# Give It, Shake It — v2 (sound described, not name-dropped)

## Audience Influence Reference
`/Users/kt/Downloads/sophia-ost/Give it, Shake it (Hook) V8-1 (V2-8).wav`

## Style of Music field
Cocky and feel-good, playful swagger, bouncy and relentless, strutting mid-tempo melodic pop-rap in B-flat minor with rolling hi-hat triplets, booming 808 sub-bass and a bright plucky synth riff, smooth laid-back male rapper with a conversational charismatic flow and clever wordplay, sliding into sung melodic hooks, stacked gang-vocal chants and hype ad-libs on the choruses, stripped-back verses opening into a hard-hitting drop on every chorus, vocal crisp and forward with clear diction, bright snappy hi-hats, crisp airy top end, tight controlled low end, glossy radio-ready mix, melodic trap

## Exclude Styles field
muffled vocals, dark muddy mix, lo-fi, distorted 808s, female lead vocal

## Sliders

**Model: v6, not v6-wild.** Variety **0**.

**1 — No audio reference**
Style Influence 78 · Weirdness 40 · **Variety 0**

**2 — With audio reference**
The V8-1 render is dark (see below), and Audio Influence will copy that muffled top end. Pick one of these:

- **Best:** split stems and upload the **instrumental only**. The vocal is then generated fresh from the style field. Stems don't count against the download cap.
- **Or:** clip 30–60 s from a section where the vocal is clean, not from the start by habit. Under 15 s loops verbatim; over 60 s fragments.

| Goal | Audio Infl. | Style Infl. |
|---|---|---|
| Keep the groove and melody, rebuild the sound | **45–55** | 45–55 |
| Keep the arrangement nearly as-is | 60–70 | 30–40 — will also keep the dull top end |
| Reference as a loose starting point | 30–40 | 60–70 |

**Length:** the reference was cut off at full volume at 3:34. The v6 FAQ lists the **Max Mode toggle** (the app switch, not the words in the style field) for longer tracks and for tracks that drift. Turn it on if this render gets cut off before the outro again.

## Measured from the reference render
`Give it, Shake it (Hook) V8-1 (V2-8).wav` — 3:35, tuning **0.0 cents** (dead in tune with A440), peak **0.54** (about −5.3 dBFS, so there's headroom for post)

| | Measured | Note |
|---|---|---|
| Tempo | **99.4 BPM**, every window from 0:00 to 3:00 | steady; "strutting mid-tempo" covers it, so no number goes in the style field |
| Beat-grid CV | 2.7% | programmed |
| Key | **B♭ minor, 0.72** | clear lead over B♭ major at 0.60; **set in the field** |
| Repeat lag | **8 beats** (0.45), with 4 and 16 underneath | a tight **two-bar** loop |
| Onset density | 3.72 per second | |
| Sub 20–60 Hz | **25.1%** | heavy 808s, as you wanted |
| Bass 60–250 Hz | **33.0%** | **58% of the energy sits below 250 Hz** |
| Hi-mid 2–6 kHz | **4.1%** | **the fidelity problem.** Syncy-Linky reads 31.5%. Vocal presence and consonants live here |
| Air 6–11 kHz | 2.8% | almost no top end |
| Dynamic range | 15.3 dB | less compressed than Syncy-Linky (11.7) |

### The "massive drop" isn't landing
After 0:30, every five-second window sits between −15.4 and −17.6 dB, except one dip to −22.2 around 2:50 (probably the half-time bridge). The chorus and the rapid-fire section play at the same level as the verses, because the arrangement stays full the whole time.

The prompt can't fix this with "wide dynamic range": Suno normalizes loudness, so that phrase works against its house style. What makes a drop land is contrast in how busy the arrangement is. So v2 strips the verses back to 808 and hi-hats, and tags the post-chorus as `[Build-up]` and the rapid-fire section as `[Drop]`.

### The ending is a cut, not an ending
The audio plays at full level (peak 0.51 in its last half-second) until **3:33.9**, then drops straight to digital silence. There's no decay and no tail, so the render was truncated. v2 closes with `[Fade out]` and `[End]` so the ending is requested explicitly. If it still gets cut, turn on the Max Mode toggle (see Sliders).

### What changed from v1
- **"Jack Harlow-style" removed.** Artist names are banned from v6 prompts, per Suno's CPO. It's replaced with a description of the sound: smooth, laid-back, conversational, charismatic, sliding into sung hooks.
- **"2026 viral TikTok banger, radio-ready, upbeat empowering vibes" removed.** They describe hype, not sound. Those characters now describe the vocal and the top end.
- **Top end and vocal presence are asked for directly,** because the reference is dark: vocal crisp and forward with clear diction, bright snappy hi-hats, crisp airy top end. The defects go in Exclude Styles.
- **Tempo is described, not pinned.** The measured 99.4 BPM stays here in the measurement block.
- **Section tags rewritten as perceptual cues.** "Viral chant, super catchy" became "gang-vocal chant, call and response". The mixed build-and-drop tag was split into a `[Build-up]` / `[Drop]` pair.
- **Performer declaration added** at the top of the lyrics field, stating the vocal setup in both fields.
- **Lyrics untouched**, apart from removing double spaces and straightening curly apostrophes. All three choruses repeat word for word.

---

## Lyrics field
Paste everything below the line.
Style field: 598 characters (limit 1,000) · Exclude: 72 · Lyrics field: 4,525 characters (limit 5,000).

--- PASTE BELOW THIS LINE ---
[Solo male lead: smooth, laid-back, conversational rapper with charismatic swagger, switching to sung melodic lines on the hooks. Crew gang vocals on the chants and ad-libs only. No female vocals.]

[Intro - bright plucky synth riff alone, male voice half-spoken, sparse]
Yeah… unlock it…
Unleash it… You got it... Shake it… (ugh)

[Verse 1 - smooth laid-back rap, dry close vocal, 808 and hi-hats only, building]
I've been looking for you, hiding in the shade
Dimming down your light, girl, you're too afraid
They told you play it safe, keep it locked inside
But I see the fire burning in your eyes
Stop caring what they think, let the real you out
The world been waiting for you, no doubt
Your weird, your wild, a beautiful liar
I need that gift, set my soul on fire

[Pre-Chorus - rap turns melodic, rising, risers]
Unlock it, unleash it — don't hold back no more
I've been waiting for you to open that door...

[Chorus - sung melodic hook, full drop, 808 slams in, gang vocals on the ad-libs]
Give it, shake it — don't slip away (no way!)
Baby, unlock it — let 'em lift
Give it, shake it — don't slip away (right now!)
Baby, you got it — show 'em how
Give it, shake it — don't be shy
Give it, shake it — feel alive
Give it, shake it — give 'em away (yeah!)
Baby, you lit — I'm here to stay!

[Build-up - gang-vocal chant, call and response, snare roll and risers climbing]
Give it, shake it — give 'em away (lit!)
Unlock the flame, let 'em play (lit!)
Give it, shake it — give 'em away (lit!)
Shake what you got, make 'em SLAY... (lit!)

[Drop - rapid-fire double-time chant, full beat, earth-shaking 808s, dance-floor energy]
Give it, shake it (ooh!)
Tease it, taste it (woah!)
Drip it, dip it (ooh!)
Rock it, drop it (woah!)
Feel it, heal it (ooh!)
Crave it, rave it (woah!)
Touch it, crush it (ooh!)
Love it — trust it (woah!)
You got it — you lit!

[Verse 2 - tighter double-time rap flow, playful swagger, arrangement pulled back to 808 and hi-hats]
I've been searching for you, the real you inside
Stop playing small, let the true you ride
Your laugh, your cry, your holy whore ways
Light up my world in a thousand days
They want you dimmed to make 'em feel tall
But girl, you're magic — stand up, give it all
The world's been waiting for you to break free
Your spark — lifting us to the extreme

[Pre-Chorus - melodic, synth swell rising]
Unlock it, unleash it — oh, watch me feel...
Your light — making the world HEAL...

[Chorus - sung melodic hook, full drop, 808 slams in, gang vocals on the ad-libs]
Give it, shake it — don't slip away (no way!)
Baby, unlock it — let 'em lift
Give it, shake it — don't slip away (right now!)
Baby, you got it — show 'em how
Give it, shake it — don't be shy
Give it, shake it — feel alive
Give it, shake it — give 'em away (yeah!)
Baby, you lit — I'm here to stay!

[Build-up - gang-vocal chant, call and response, snare roll and risers climbing]
Give it, shake it — give 'em away (lit!)
Unlock the flame, let 'em play (lit!)
Give it, shake it — give 'em away (lit!)
Shake what you got, make 'em SLAY... (lit!)

[Drop - rapid-fire double-time chant, full beat, earth-shaking 808s, dance-floor energy]
Give it, shake it (ooh!)
Tease it, taste it (woah!)
Drip it, dip it (ooh!)
Rock it, drop it (woah!)
Feel it, heal it (ooh!)
Crave it, rave it (woah!)
Touch it, crush it (ooh!)
Love it — trust it (woah!)
You got it — you lit!

[Bridge - half-time, stripped back to synth pads and soft 808, sung, sincere and emotional, building]
You're a genius, I feel it in your root (so deep)
Let it drip, heaven to earth — cream to peak
Your creations come from passion untamed
Break free — from their whips and chains
You're a queen — divinity is your right
Reclaim your crown — light up the night!

[Final Chorus - fullest arrangement, highest energy, full drop, dance-floor energy]
Give it, shake it — don't slip away (no way!)
Baby, unlock it — let 'em lift
Give it, shake it — don't slip away (right now!)
Baby, you got it — show 'em how
Give it, shake it — don't be shy
Give it, shake it — feel alive
Give it, shake it — give 'em away (yeah!)
Baby, you lit — I'm here to stay!

[Post-Chorus - gang-vocal chant, call and response, full beat]
Give it, shake it — give 'em away (ooh!)
Unlock the flame, let 'em play (woah!)
Give it, shake it — give 'em away (ooh!)
Shake what you got, make 'em SLAY... (woah!)

[Outro - beat drops out, plucky synth riff pulsing alone, male voice half-spoken]
Unlock it... (you got it)
Unleash it... (we need it)
GIVE IT...
SHAKE IT...

[Fade out]
[End]
