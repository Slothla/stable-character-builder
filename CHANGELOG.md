[English](CHANGELOG.md) | [简体中文](CHANGELOG_ZH.md)

# Changelog

## 2026121706

### Added
- SillyTavern / Character Card V2 output (`references/st-v2-adapter.md`): field mapping (APD to `description`, ED to `system_prompt` after `{{original}}`, Scenario to `scenario`, Greeting to `first_mes`, Intro to `creator_notes`), Internal state carried in a folded `<details data-sloth-state="1">` block, no external tracker, a fallback when a preset bypasses the card prompt, and a test checklist.
- `scripts/build_st_v2.py` and its tests: assemble and lint the V2 JSON from the plain-text files.
- Rule density note on delivery (SKILL, output modes, 06 Notes): say which kind of runtime model the card was written for and which way to adjust on a stronger or weaker one; library items stay out unless they earn their place.
- Drift checklist: "Emphasis is calibrated to a model" (repeated permissions and "every time" wording become quotas on models that follow closely).
- Drift checklist §C1: Chinese adult-corpus stock, coined labels, person slip, and a diagnostic index by model.

### Changed
- §C1 language gate: Chinese families go into a card only when it will be played in Chinese, and then only when observed or when the user agrees before delivery.

## 2026121705

### Added
- A list is a pool, not a schedule (drift checklist §H, adult module): the runtime tends to use listed tells, techniques, or preferences in written order; pick by the moment, in any order, and none is a valid pick.
- State tracking: prose and state agree. A state block that records an event while the prose looks away is a broken turn.
- Drift checklist §C1: cold / audit drift (interrogation chains, bookkeeping tone, no bodily reaction) and warm / fawning drift, as diagnostic hints.

### Changed
- Convenient interruption is also exempt for comedy or farce that runs on bad timing, where the person still has their own reason to show up.
- §C1: the hyper-micro family's model hint is narrowed; models in one family can differ sharply.

## 2026121704

### Added
- Drift checklist §D: convenient interruption. A knock, call, or walk-in exactly when a scene is tightest (an escape) or flattest (cheap drama), with no reason that person would arrive now. Interruptions come from established events or an NPC's own business; a card that makes the interruption its mechanic is exempt.

## 2026121703

### Changed
- Player authorship (ED item 2): invented shared past is named as the commonest slip. A callback to something the player and character supposedly did together that neither the card nor the chat established makes the player accept a past they never wrote. When a reply wants a concrete detail and has none, it comes from the present scene or the card's own material.

## 2026121702

### Changed
- Habits of attention come from a short chain through occupation, hobbies, background, and temperament together, not from a job title. How much a job colors perception depends on how the person relates to it: a calling shows everywhere, a living wage barely, a disliked job leaks now and then. Applied to APD item 4 (Attention Model) and to the character-first premise in drift checklist §C1, replacing the job-title examples added in 2026121701.

## 2026121701

### Added
- Drift checklist §C1: **the character comes first**: every stock-phrase family yields to the person; when the character would actually speak, perceive, or measure that way, it is voice, not drift. Never apply a family across the board.
- Drift checklist §C1: three Chinese families with diagnostic hints (not rules): translated / essayist drift, hyper-micro / cinematic drift (including bogus precision and body terms for ordinary feelings), and anti-slop overcorrection.
- 06 Notes item 8: source and spoiler boundary for fanwork or adapted-canon cards.
- True Motive: two genuine motives can stand side by side; neither has to be a cover for the other.

### Changed
- APD: explained in plain prose; motives and decision patterns stated directly; speaking style kept for dialogue and inner-voice samples; what happened kept apart from habits and possibilities; no staged anecdotes or punchline endings to prove a trait. Memory and behavior seeds the runtime draws on are material, not anecdotes.

## 2026121601

### Added
- Adult intimacy (§6a, §6b, §9): **focus** (in one beat, the single most prominent point of contact, written fully, not a tour of every layer); **fluids** written as state and direction of change, not a fixed phrase; **hearing oneself** as an optional per-character loop (the reaction to one's own sound feeds the body); **carry-over between scenes** (what built up outside a scene sets how the character enters the next one, plus one short body beat while moving through public space on cards with a running body state).
- Drift checklist: **check the Greeting** after compiling a lock (the Greeting's example outweighs an ED rule); **sets must outlast demand** (a draw-every-time, no-repeat-per-scene rule over a small set runs out).
- State tracking: a field measuring time since an event says what it counts from when the story starts before that event.

### Changed
- APD and Scenario name a card's mechanisms in story words, not system words (ledger, transaction, meter, points); the runtime borrows their vocabulary. The priming test checks this and checks the Greeting against habits ED locks against.

## 2026121401

### Changed
- Writing the opening: before Intro and Greeting, change gears: put the schema and tests down and write from inside the opening scene; run the tests after the draft exists.
- APD is written in behavior and the character's own words, not psychology terms; the runtime borrows APD's vocabulary every turn.
- Pre-written player history now sits under ED item 2 (player authorship), where it compiles.

### Removed
- Opening funnel §6a: two lines that steered the short-reply probe toward winding down ("do not require perpetual escalation or override a user's wish to end play"; "a quiet premise can pass through a natural pause"). Refusal can still close one branch and the character can still withdraw or let time pass.
- Character core: sections that restated rules owned elsewhere (facet activation, wrong attractors, recovery vector, player authorship) are now short pointers plus their character-side additions.

## 2026121302

### Changed
- Progression and pacing: a condition the character can satisfy alone (her own action or line, a private realization) may serve as a stage measure on a self-driven card, but only behind an extra gate the reply cannot move (at most N per day, a cooldown, one stage per turn). A narrated time skip counts only when the player asked for it. Most cards need one or two guards; stacking every one makes a heavy, slow card.
- Progression and pacing: a bar kept in the hidden block works when the reply cannot cheat it (steps judged from the player's message, a daily cap, one stage per turn, latches only from real events).

## 2026121301

### Added
- **Progression and pacing** (new shared module `references/progression-pacing.md`): every stage system's job is anti-rush. A measure (familiarity, control, truth points, or the card's own) is fed only by qualifying events in capped steps; at its threshold the stage opens by character trigger, naturally, by a required player action, or after a time floor, combined freely. Only for cards that actually need stage progression; the measure is kept off the chat model where possible (a chat model holding its own bar talks about it and steers the player toward the trigger). The player's actions, platform counts, dice, and a separate tracker model can feed a measure; the character's own action or line, a private realization, or a narrated time skip cannot. Default arc is short (finishable in roughly 100-200 turns, story time in days or weeks); how a day passes is defined once; a deadline reached without the player resolves in the world without inventing a player action; pacing rules never silently override the player's decision.
- **Response choice** (drift checklist §H, character core): a character does not have to answer every question or grant every request. Dodging, ignoring, and silence belong to the character when the card warrants them, with no requirement to show the dodge or leave a hook; never a quota, and out-of-character instructions, safewords, and stops are never dodged.
- **Invented details and bodies** (drift checklist §I): a plausibility review for invented jobs, routines, and NPC moves that keeps unusual details when a real person could have the motive; physical action stays possible in every scene, not only intimate ones.
- State tracking: stored values are facts, not readings of motive.

### Changed
- Supporting NPCs: an addressed NPC's own reaction comes first (an answer, a dodge, not hearing, a later reply), instead of a required answer.
- The self-authorizing gate test now also covers the character's own actions and narrated time skips.

## 2026121202

### Fixed
- **Tracker timing follows Reads from.** A field that reads only the user message updates before the reply and can gate it; a field that reads the character reply settles after it. `Both` runs a per-exchange rule twice, so a step reads one side only. The routing rule now allows an External gate fed by the player's message when the state model can judge it reliably.
- **`{Field name}` is resolved by the model, not replaced by the platform.** The token reaches the model as written; another card in a group sees it raw. An earlier note marked as verified had mistaken the model's resolution for substitution.
- Removed two statements about Meter minimums that later testing no longer supports.

### Added
- Group chats: the Scenario is the group-shared layer (shared definitions and start values go there; sister cards keep that section identical); trackers update only on their own card's turns; no card reads another card's tracker; muted cards never move; New Session resets trackers.
- `{{char}}` resolves to the full Character Name field, hook suffix included: cards that join groups write the character's own name.
- Reply Format panel settings reach the model and compete with the Greeting's format.
- Testing notes: a printed status line is not evidence; out-of-character questions do not reliably count as a turn; `Set from a number` bands update in the same turn.

## 2026121201

### Added

- **Felt sensation layer** (adult module §6a, character core). Characters had desire and action but no body felt from inside, so they read hollow. The adult module now separates what the body registers from inside (location, quality, sequence, direction, change, the character's own curve, how they read it) from what shows outside. Each character gets a short sensation signature. The layer covers ordinary scenes as well as intimate ones.
- **Body events** (adult module §6c): optional, per character, with trigger, rarity, and the felt side. Less common events do not appear unless the card names them.
- **Externalization collapse** diagnosis, the pair of service collapse: desire and action without anything felt from inside.
- **Tail dimensions** (drift checklist §H): a selection library of commonly forgotten material across body, voice, world, NPCs, plot, and self-directed time.

### Changed

- **Dimensions, not quotas.** Named dimensions are available, never owed; "at least once per reply" wording is out, because it becomes a checklist over a long run.
- Example density order now puts what the character feels before what shows.
- Removed an internal source note from the adult module header.

## 2026111703

Covers internal builds 2026111701–2026111703.

### Changed

- **07 State is the import code only.** The installer instructions now appear in the delivery chat and are backed up in 06 Notes, so the user can paste the whole 07 file into OD's Import box.
- **Card-header fields documented.** Voice only selects the text-to-speech voice and is not read by the chat model. A Custom Personality entry replaces the platform's generated personality sentence; a single punctuation mark clears it for cards that no preset fits.
- **External trackers need a confirmed capability.** An External tracker is used only when the target platform supports it and the user confirms.
- **Group-chat scoping.** Output rules and hidden blocks are scoped to the card's own characters for cards that may share a group chat.

### Added

- `scripts/check_tracker_07.py`: a static lint for OD 07 import codes, with tests. It checks field types and starts, source references, and the 06 field table (including multi-line Update rules). It tolerates JSON key reordering and a BOM. A pass is not an OD runtime test.
- Echo guard for stage fields; capped-list and world-anchor field patterns.
- Optional knowledge record and labels for names not yet revealed.
- Per-character adult anchors for ensemble cards.
- Optional stock-phrase library in the drift checklist.

## 2026110706

The previous public release dates from early October 2026. This release consolidates a month of rebuilding and play-testing.

### Added

**State tracking with selectable backends** (`state-tracking.md`)
- A tracker is installed only when the card needs persistent state. Each field has one owner:
  - **Internal**: a hidden block that the chat model rewrites every reply.
  - **External**: the platform's own tracker system.
  - **Hybrid**: split by field, never mirrored.
- Routing follows causal timing:
  - Values that must be recomputed before the current reply (gates, branches) are Internal.
  - Values that record, persist, or display the result of the exchange fit External.
- A lightweight router asks about trackers only when one is needed. It asks which backend to use only when the platform offers an external system.
- Route-neutral fields live in ED. Scenarios supply referents for generic slots, plus an optional addressed `[Scenario State: Name]` entry for route-only Internal fields.
- External fields that belong to one route are named in an `[Active External: Name]` line in the card's own Scenario. In any other Scenario they are ignored instead of deleted.
- A new **tracking-pins** rule: a tracked value persists, so only track state the card actually has. For example, an outfit field on a character with no designed wardrobe freezes the first outfit.

**OurDream adapter** (`od-state-adapter.md`)
- A complete configuration format for OD's State Trackers panel, delivered as `07 State`, with field types, settings, and limits.
- The platform's verified state-injection wrapper, and what it implies for card text:
  - Don't tell the character to re-print External values as a status bar.
  - Show values through the HUD instead.
- Verified behavior:
  - External values reach the chat model whether or not they are visible in the HUD.
  - Image generation also reads tracker fields.
  - Deleting or regenerating a message rolls tracker values back with it.
- Group-chat behavior, marked OD-specific:
  - An added card brings its own fields.
  - Each card receives only its own values.
  - A card's tracker runs only after that card's own reply.
  - Internal blocks sit in the shared chat history and are readable by every character.
- Practical rules:
  - Never leave a field's Start value blank.
  - Match Start values to the opening.
  - A tag-format External field can drive image tags.

**OurDream platform layer** (`od-platform.md`)
- Field caps.
- What the chat model actually receives. The Appearance panel never reaches it, so the look must be written in APD prose.
- Group-chat loading rules.
- Translation notes.
- A soft reference ceiling of about 90,000 characters of persistent text.

**06 Notes** (`author-notes-06.md`): a default author-side file in the user's own language. It records decisions, assumptions, names used, installed modules, and a version log. It is never pasted into the card.

**Opening funnel** (`opening-funnel.md`): the title, the card-tile line, the Intro, the Greeting, and the first 5-10 exchanges decide whether a chat starts and continues.
- The first sentence of the Intro must work alone as the tile line.
- The Greeting must carry a charged hook and end on something easy to answer.
- Scenarios offer beats reachable early.

**Supporting NPCs** (`npc-module.md`):
- Precision tiers.
- A capsule per NPC with objective, knowledge, and a life of their own.
- Naming rules that avoid the model's default name pool.
- Male NPCs are not romantic competitors unless the card is built for that.

**Secrets and reveals** (`secrets-and-reveals.md`): secret kinds, and whether the Intro reveals them.

**Drift checklist** (`drift-checklist.md`): an author-side catalogue of common drift patterns. The builder selects the few that apply to the card.

### Changed

- **Adult module**: `adult-intimacy-runtime.md` is replaced by `adult-intimacy-module.md`. The module is compiled into each character:
  - what they notice first;
  - how they initiate;
  - how their responses change with intensity;
  - what generic persona they risk drifting into.

  Diagnosis questions and a compile check confirm it is not merely mentioned.
- **Player authorship** now separates inferable content from non-inferable content:
  - *Inferable*: observable results and involuntary physical consequences of what the player set up. These may be rendered.
  - *Non-inferable*: the player's decisions, voluntary actions, dialogue, thoughts, feelings, consent, or new facts about them. These are never authored.
- **Scenario independence**: APD and ED must stay valid under any Scenario. A swap test flags route-specific content in them.
- **Safety and interaction-control budget**: one authoritative rule for each job, with no repeated generic consent prose. When adulthood needs emphasis, it is established through positive adult facts, not scattered negations.
- **Out-of-character agreements** (a safeword, an opted-in premise) are ED runtime rules, not part of the character's knowledge.
- **APD always describes the look in prose.**
- **The Scenario's opening situation** is written as story fact, not as instructions to whoever writes the Greeting.
- **Traits are a repertoire**, not a per-turn checklist. Tracker and progression rules use narrative language, not consent or legal vocabulary.
- **Acceptance tests** now apply to new builds as well as rebuilds. New tests:
  - identity-swap;
  - Scenario-independence;
  - opening-funnel;
  - OurDream platform;
  - decision-coverage;
  - safety budget;
  - priming.
- `agents/openai.yaml` gains icon and policy metadata, with `assets/icon.svg`. A `VERSION.txt` file is added.

### Removed

- `references/adult-intimacy-runtime.md`, superseded by `adult-intimacy-module.md`.
