# Module: OurDream State Adapter (shared v2026121202)

Shared module. An identical copy ships in ACA and SCB; edit both together.
Read this only when the target platform is OurDream (OD) and a tracker is installed. It implements the backends defined in `state-tracking.md` on OD. On other platforms, map the same backend semantics to that platform's own persistence mechanism instead.

Evidence labels in this file:
- **Verified:** confirmed by the Skill author's direct OD use or the supplied current UI.
- **Unverified:** plausible platform behavior that has not yet been directly tested; do not make load-bearing design depend on it.

## 1. Internal backend on OD: the hidden state block

- **Carrier:** ED makes every reply by this character end with one hidden state block. OD keeps HTML comments in fields and hides them in chat. A hidden state block and an image footer can coexist.
- **Namespace:** the block is labeled with the character's own name, so a character reads and updates only its own block. In a group chat the block is not private: it sits in the reply text, and the chat history is shared, so every other character can see it. Put nothing in it that another character must not know. Per-character state that must not sit in the shared reply history can use External (§2.5): Nov 2026 tests found a card receives only its own External injection. This is a platform observation, not an absolute confidentiality guarantee; retest if secrecy is load-bearing:

  ```
  <!-- [State: <Character Name>]
  Key: value
  Key: value
  -->
  ```

  One field per line; five or more compact fields may use one line (`Key:value|Key:value`). English/ASCII keys, always in the same order. **Do not put an instructional placeholder such as `<Scenario supplement...>` inside the literal block template.** If the current Scenario supplies an Internal supplement, append its actual fields after the fixed fields before the closing comment.
- **Read rule (best-effort):** at the start of each reply, prefer the latest block labeled with this character's name. Never intentionally read or continue other-name/unnamed blocks. In group chats a different model may copy this character's *whole* block, owner name included; this minimal owner label is a formatting guard, **not** a trustworthy author signature. Do not claim it fully solves copied-state contamination or install elaborate authentication.
- **Every hidden block carries its owner:** the same naming applies to any other hidden block a card writes (an event or transaction block, an image footer): its first line names the card's character or ensemble, and the card reads only blocks with that name (`od-platform.md` §3). Update only from what happened in the latest exchange, by the card's update rules, and write the new block at the end.
- **First appearance without a block:** when this character has no block of its own yet (for example, the card was added to an existing group chat and its Greeting was never read), start from the Internal defaults in ED, append the Internal supplement fields of any `[Scenario State: <Character Name>]` or `[Scenario State: all]` entry in the Scenario in use, and write the character's first block at the end of that reply.
- **Initialization in single chat:** the Greeting ends with the initial Internal block, so the first reply has a value to read and the format is demonstrated. The Greeting's block contains only Internal-owned fields: cross-route fields, Internal generic slots, and any Internal supplement fields of the card's own Scenario. External fields are not mirrored into it.
- **Carry forward:** every field in the character's previous Internal block appears in the next one; when unsure, keep the previous value.
- **Group chats:** every character in a group chat, the starter card or an added card, reads the Scenario in use (the starter card's own, or the group chat's own Scenario when one is set; verified with the Skill author's builder cards). So an added card's generic slots and Internal supplement can bind to that shared Scenario, by the binding rule in `state-tracking.md` §5.
- **Visibility:** hidden by default; a visible status line only when the user wants one, and then only for Internal fields (OD forbids re-printing External state; see §2.1).

## 2. External backend on OD: 07 State (State Trackers panel)

07 is **OurDream-only** configuration for the card's **State Trackers** panel. The 07 file holds import code only and is never pasted into APD, ED, Scenario, Intro, or Greeting. The user imports it through `Tracker options` → `Import` (§2.8), then finishes any manual settings. **At delivery, give the actionable setup instructions in the chat itself**, not just "see 06 Notes"; include the import option, any manual thresholds with exact sources/bands, additional global/edit settings, save and first check. Keep the same detailed steps and readable field table under `07 Setup` in 06 Notes as a backup. For SCB on other platforms, first confirm the target supports an external tracker and the user chose it; never send OD JSON or OD UI instructions as generic platform guidance.

Panel labels in this file follow the English UI. The user's panel may show them machine-translated, and wording changes between OD updates: match settings by position and function, use the user's wording when talking to them, and keep field names, values, and rules in the card's language.

### 2.1 Runtime pipeline and visibility

- **Verified (Nov 2026): timing follows Reads from.** A field that reads only the user message is updated **before** the character reply, so the current reply already receives its new value and can use it as a gate (single chat and an added card in a group chat). A field that reads the character reply settles **after** the reply and reaches the next turn. `Both` runs a per-exchange rule on both sides, so a step counts twice (a +4 rule added 8): give a per-exchange step exactly one side. The chat model also receives the user's message and visible history directly, so it can react to a fresh event before any field settles. Use Internal when the value must be judged from the reply itself before it is written, or when a wrong judgment would break the card: the state model's own updates are not fully reliable (an explicit set-to-value instruction was ignored in testing) (`state-tracking.md` §2-4).
- **Verified:** after the external state is updated, OD exposes the current tracker state to the **chat model as `Internal state` context**. This is independent of HUD visibility. The chat model can therefore read External-owned values without maintaining them itself.
- **Verified:** OD's image generation also reads External tracker values; the built-in Outfit preset exists for exactly this. An External Outfit or similar field therefore shapes generated images as well as the chat model's context. When a card also writes an image footer that describes the same thing (clothing in a styling line, say), the two must agree. Which one dominates is unverified and depends on how OD assembles the image prompt and on format: a Danbooru-style tag footer probably outweighs a prose Outfit value on anime models, while two tag-format sources are an open question. Pick a primary source per card, keep the other consistent with it, and record the choice in 06. An External Text field can also be the tag source itself: its Update rules tell the tracker to write the value as Danbooru-style tags, in the same form a card's footer would use (reported to work by community creators; Max chars 400 is enough for a styling line). The built-in Outfit preset's prose wording is a beginner default and is weaker for image generation; customize the rule rather than keeping it.
- `Reader sees value` controls whether the field is shown in the player's chat HUD. It does **not** control whether the chat model receives the Internal state.
- `Reader can edit state` is panel-level and allows the reader to change visible HUD values.
- `{Field name}` is a **reference token** (the panel shows it per field as `Reference in text as {Field name}`, built from the field's label). **Verified (Nov 2026): the platform does not replace it.** The token reaches the chat model as written, and the model resolves it from the speaking card's own injected values: asked to quote such a line, the model returns the braces, and another card reading this card's text in a group sees only the raw token. (An earlier note that the platform filled the value in was the model's own resolution.) Use a token only where a sentence should carry the live value ("The current stage is {Stage}."); it is never needed for the model to know the state, which is already injected. A token that matches no field name exactly resolves to nothing. Renaming a field changes its token: update every card sentence that uses it.
- External-owned fields are read-only from the chat model's side: the chat model may react to them, but never writes, mirrors, or re-derives them in its Internal block.
- **Verified injection wrapper** (observed identical on two cards, Nov 2026). Each reply, the speaking character's own tracker values arrive in this form, placed with the user's message:

  ```text
  <Character Name>'s current state — treat this as authoritative ground truth and stay consistent with it; you may reference it naturally in-character, but do not re-print it as a status block or HUD in your reply:
  - <Field>: <value>
  - <Field>: <value>
  ```

  Consequences for card text:
  - The platform already declares these values authoritative. ED does not repeat "trust the tracker"; it only says which fields are External so the chat model leaves them out of its own block.
  - Never instruct the character to print External values as a status line, stat block, or HUD: that fights the platform's own instruction and runs unreliably. A player-visible value is shown with `Reader sees value`. Values may surface naturally in the prose ("it's past eight already").
  - Fields with an empty value are still injected as empty lines, which invites the chat model to fill them in on its own; see the Start rule in §2.6.
- The same message also carries a platform reply-length line (for example `[Length check for your next reply: usually 30-40 sentences, but shorter when a quick beat serves the moment better; never pad.]`). A card's own length rule competes with it; see `od-platform.md` §2.
- **Testing:** a tracker's value is read from the HUD, never from the character's account of it. Characters asked about their state confidently describe values that are not there yet, and "writes" that never happened. **Observed (Nov 2026):** the tracker settled about 30-40 seconds after the message was sent, and the open chat's HUD did not always refresh; reload the page before reading a value.
  - A status line the character prints in its reply (often copied from the Greeting's format) is an Internal tracker kept by the model: it drifts and is never test evidence.
  - Turn counting: ordinary story messages always count as a turn, even nonsense; questions asked out of character inside the chat count only sometimes; `/analyze` commands never count. Test counters with story messages.
  - New Session resets every tracker value; pressed inside a group, it opens the starter card's single chat.

### 2.2 Per-field configuration

For every field output these settings in the same order the panel presents them:

1. **Name**
2. **Type**
3. **Type-specific settings**
4. **Update rules** — read by the state model only, up to 4,000 characters. Fill this even though the UI marks it optional. Use a concise plain-language rule plus hard positive and hard negative examples when ambiguity is plausible.
5. **Reads from** — `Both`, `User message`, or `Character reply`. This means **which side of the exchange is allowed to change the field**, not merely which text the tracker can inspect. A User-message-only field must not change solely because of the character reply, and vice versa.
6. **Resets every turn** — enable only for one-off fields. **Verified behavior:** the field returns to its Start value each turn unless the new exchange sets it again.
7. **How this field is set** (Text) / **Adds up from** (Meter, Number) — `Not linked` for an ordinary field updated by the state model; otherwise a computed field (§2.7).
8. **Reader sees value** — on/off HUD visibility.

Type settings:

- **Yes/No:** `Start`. Best for latches.
- **Option:** `Options`; `Allow multiple`; `Start`. Best for discrete states and bands, named as states (`Wary`, `Settled`) rather than numbers. State how far one turn may move. With `Allow multiple`, use related flags such as clues found. Persistence is rule-driven: when selected options should remain active until a named removal event, say that explicitly in Update rules rather than assuming a universal platform rule.
- **Meter:** `Min`; `Max`; `Start`; `Meter Color` (Pink, Red, Green, Gradient); `When it fills up` (`Stop at the top` or `Start over`). Store a signed conceptual scale shifted so the meter begins at zero.
- **Number:** `Start`; optional `Max`; `When it fills up`: `Stop at the top`, or `Start over` and optionally `add 1 to` another Number. **Verified (Nov 2026):** the carry works (a counter that passed its Max went back to 0 and the target rose by 1). Best for counts, bounded numeric state, and step counters ("three shared evenings make one stage").
- **Time:** `Start` as `HH:MM` (for example `12:00`); no date. Best for an in-story clock. A date with weekday stays a Text field (`2026-11-13 (Friday) 20:10`), whose Update rules advance date and weekday together.
- **Text:** `Start`; `Max chars`. The UI defaults to 100 characters. **Verified:** the maximum is 400. Best for compact descriptive state such as outfit or location.

Choose types the way `state-tracking.md` §1 chooses a representation: use the representation the gameplay actually needs, not the most impressive-looking widget.

### 2.3 Panel-level Tracking instructions

`Tracking instructions` are global rules for the **tracker AI only**; the chat model never reads them. Keep them short and state-engine-specific. Do not put character personality, dialogue style, anti-drift locks, relationship prose, or scene-writing instructions here.

A compact baseline when needed:

```text
For persistent fields, preserve the current value unless a field-specific rule or an established event changes it.
Use only evidence permitted by each field's Reads from setting and events established in the exchange; do not invent unobserved events.
When evidence is ambiguous, keep the current value.
Field-specific Update rules override these global defaults.
For fields with Resets every turn enabled, begin from Start each turn and set a new value only when that exchange triggers it.
```

Omit lines that the individual field configuration already makes unnecessary. The goal is consistency, not a second copy of every field rule.

### 2.4 Built-in OD Suggestions

The current OD UI offers convenience presets for **Outfit, Location, Mood, and Affection**. They are shortcuts, not mandatory fields and not SCB defaults. Use them only when their semantics fit the card; customize or ignore them freely.

- **Outfit** — `Text`; Start `casual clothes`; Max chars `100`. Built-in rule tracks each visible garment with its current state, removes garments when taken off, notes where removed items went, and updates when clothing changes. Good External candidate because it is descriptive, persistent, and easy to lose in long context.
- **Location** — `Text`; Start ships blank in the UI: replace it with the actual opening location before delivery (§2.6); Max chars `100`. Built-in rule asks for a specific place plus room/spot and updates on movement. Good External candidate when exact current location should persist or display.
- **Mood** — `Option`; options `content`, `happy`, `flirty`, `annoyed`, `sad`, `excited`; single-select by default; Start `content`. Built-in rule picks the closest current emotional label and changes only on a clear shift. Treat this as a **coarse convenience HUD**, not a replacement for nuanced cognition, mixed emotions, or private/public emotional asymmetry.
- **Affection** — `Meter` `0–100`; Start `20`; built-in rule rises with warmth, honesty, and shared moments, falls with rudeness or neglect, and limits movement to at most 5 points per message. Treat this as one **coarse relationship meter** only. Do not install it by habit on cards whose relationship logic separates trust, liking, attraction, disclosure, cooperation, rivalry, intimacy, or other dimensions.

The Suggestions prove that External is not limited to numbers: OD itself uses Text, Option, and Meter presets. Backend choice is about the field's execution job and update timing, not whether a value is numeric: pre-response formal control belongs Internal; post-response persistence/display/record work fits External.

### 2.5 Practical limits and evidence status

- **Verified (Nov 2026):** the panel's code import and export work (§2.8); a computed field (§2.7) is recomputed by the platform, not by the state model. Import accepts one-line and pretty-printed JSON, and parses the pasted text strictly: any other text pasted with the code is rejected as `That code is not a valid tracker`.

- **Verified:** Text `Max chars` can be set up to 400.
- **Verified:** update timing follows each field's Reads from (§2.1).
- Option persistence depends on the configured Update rules; do not claim a universal persistence law beyond what the rule requests.
- Everything below marked "group chat" is OurDream-specific; do not carry it to another platform without testing there.
- **Verified:** tracker state follows the message history. Deleting or regenerating a message rolls the External values back with it, so a rerolled reply leaves no orphaned value and the card needs no undo mechanism of its own.
- **Verified (group chat, Nov 2026):** a card added to an existing group chat brings its own External fields; the HUD shows one panel per card, with that card's Start values.
- **Verified:** each card's External values reach that card's own replies (the injection wrapper in §2.1 is labeled with its name).
- **Verified (Nov 2026):** a card's tracker runs only on that card's own turns (four alternating story messages: each card's per-message counter moved only on its own turns). Another character's turn does not update it, even when it changes a fact the field tracks, and a muted card never speaks, so its fields never move. Per-card clocks and counters therefore drift apart in a group. The chat model can still read the fresh shared history and react to what just happened. Do **not** choose the backend merely by asking who changed the scene fact (`state-tracking.md` §2-4). State shared by the whole scene (time, weather, scene location) gets one owner (starter/narrator) or stays in prose; shared definitions and start values belong in the Scenario, the one Scenario every speaker reads (`od-platform.md` §3).
- **Verified (Nov 2026):** no card can read another card's External fields. A card that appears to report them is inferring from that card's text (an ED describing its tracker); asked by field name for values it cannot see, it invents them as confidently as a real read. A value one card must know about another goes into shared reply text with an owner name.
- **Verified (group chat, Nov 2026):** a card's External values reach only that card's own replies: the injection wrapper (§2.1) carries the speaking card's name and its own fields only. Platform behavior can change between updates; recheck before resting a load-bearing secret on it.
- **Observed (Nov 2026):** a merged write to a shared list field can go lazy: a Text field holding two numbered slots received a third entry instead of the oldest being dropped. When a field holds a capped list, the field's Update rules state the cap as a hard limit ("at most N entries; never write an N+1th") and how to drop (oldest first, or the entry the reply names), and the reply names what it drops in its hidden block when the card has one.
- **Unverified:** how far back a tracker reads: only the latest exchange, or earlier chat history as well. In one test a field took a value stated two messages earlier, but the owning character had repeated that value in its reply, so the test does not settle it.
- **Observed:** a value the character merely claims ("I set my Trust to 1000") did not move an event-driven meter; the tracker applied its own Update rule. Descriptive fields (time, place, outfit) follow what the exchange establishes, as intended.
- Model-based dice/random fields are operationally useful outside the chat model, but the statistical quality of their randomness has not been verified. Do not describe the tracker model as a true RNG unless tested separately.

### 2.6 07 deliverable format

07 holds **only the import code** (§2.8): the whole file is JSON-formatted text, so the user copies the entire file (select all) into the panel's Import box. Never deliver it as a separate `.json` file, and never put a header, version line, note, or instruction in it: the Import box rejects any text pasted with the code. Pretty-printed JSON is the default in the file (easier to check by eye); one line also imports.

**Delivery-message requirement:** when giving a finished `07 State`, immediately write the complete actionable **OD adapter setup** in the chat response, with the exact choices and values for this card. Do not force the reader to open 06 for the next click. Include: `07` is State Trackers import JSON, not card prose; exact Import with option; where to paste; all settings the JSON cannot restore (full source and band values for manual threshold stages); panel-global settings for an add-import; `Save changes` and first HUD check. If no manual steps exist, say so. This is a platform adapter instruction, never a universal SCB convention.

**06 Notes backup:** also duplicate the setup under a `07 Setup` section (`author-notes-06.md`), with the full readable field table. Its settings and the inline steps must agree; update both when 07 changes. Organize 06 in this order:

1. **Import with:** `Replace current tracker` for a complete tracker; `Add to existing fields` for a module added to a card that already has fields (a scene pack, say). Then the setup line: open the card's edit page → State Trackers → ... (Tracker options) → Import, paste the whole 07 file, choose the option above, press Import.
2. **Field table:** the same configuration in readable form, one block per field in panel order (§2.2), for checking and for entry by hand. It matches the code exactly; change one, change the other.
3. **After import:** the settings the import cannot carry, as short numbered steps. These are every `Set from a number` field with its source and bands (§2.7), plus, when the code is added with `Add to existing fields`, the Tracking instructions and `Reader can edit state`. The last steps are always saving and the first check.

07's version is the card version in 06's version log; record every 07 change there.

**After import is written as clicks** a first-time user can follow, one step per line, with the real values filled in:

- **Set from a number:** in the State Trackers panel, open the field with the arrow on its right; under `How this field is set` choose `Set from a number`; under `Set from` choose the source field; in the first band row type the upper number and the stage name; press `Add band` for each further row; type the top stage name in the last box (`above that`).
- **Tracking instructions** (with `Add to existing fields` only): scroll to `Tracking instructions` at the bottom of the panel and paste the given text below anything already there.
- **Reader can edit state** (with `Add to existing fields` only, when it should be on): switch it on near the bottom of the panel.
- **Save:** close the panel with the X at the top left, then press `Save changes` on the edit page; the panel has no save button of its own.
- **Check:** open a new chat, send one message, and read the HUD after the reply; reload the page if a value looks stale.

**Field budget:** at most three **model-updated** External fields by default. Each one adds work for the state model every turn and can drift. Computed fields (§2.7) do not count against this budget, because the platform computes them. Each still adds a HUD line and a context line, so add one only when the card reads or shows it.

- **Only state the card has:** the tracking-pins rule in `state-tracking.md` §1 applies to External fields too. Do not add a preset such as Outfit to a card that has no wardrobe design.
- **Start matches the opening:** each field's Start is the value the Greeting opens with (Outfit: what the Greeting describes; Location: where it opens). The tracker first runs after the first reply, so until then the chat model reads Start; a mismatched Start means the first reply works from a wrong value. Never leave Start blank: an empty field is injected as an empty line and the chat model tends to invent a value for it, which the tracker may then adopt. When there is no real opening value, use an explicit one such as `none yet`. A computed field's Start is the value it would compute from the other fields' Starts. For an added card in a group chat, whose Greeting is never read, Start is also the only opening value it has.
- **Every model-updated field has Update rules,** even a single line such as "Keep the current value unless she changes clothes." **Observed (Nov 2026):** a field left without rules was filled by the state model with invented text.

07 file (the code and nothing else):

```text
{
  "ourdreamTracker": 1,
  "fields": [ ... ],
  "instructions": "..."
}
```

06 Notes, section `07 Setup`:

```text
## 07 Setup

Import with: Replace current tracker | Add to existing fields
Setup: open the card's edit page → State Trackers → ... (Tracker options) → Import. Paste the whole 07 file, choose the option above, press Import, then do After import (importing does not save the card).

FIELD 1
Name: ...
Key: ...
Type: ...
Start: ...
<Type-specific settings in panel order>
Update rules: ...                  (model-updated fields)
Computed: <setting and sources>    (computed fields, instead of Update rules)
Reads from: Both | User message | Character reply
Resets every turn: On | Off
Reader sees value: On | Off

FIELD 2
...

Tracking instructions:
...

Reader can edit state: On | Off

After import:
1. Trust Stage: open it with the arrow on its right → How this field is set: Set from a number → Set from: Trust → first row: 3, Wary → Add band → second row: 7, Warm → above that: Close.
2. Close the panel with the X at the top left, then press Save changes.
3. Open a new chat, send one message, and check the HUD after the reply.
```

For a route-specific External field, 07 owns the field's Start and Update rules. Do not duplicate that field in `[Scenario State: ...]` or the hidden Internal block. If the Scenario is swapped and the field no longer applies, revise 07 with the route.

A good split use follows causal timing rather than labels: Internal keeps a disclosure gate or other value that must be recomputed before the current reply; External keeps a persistent outfit/image snapshot, location HUD, resource/count, visible meter, or later-turn dice result that is settled after the reply. A relationship meter can also be External when it is only a displayed summary, while an outfit-related control can be Internal if a formal value truly gates the current reply.

An initiative example: a `Boredom` Number (+1 for each exchange in which nothing new happens; back to 0 when something does; Reads from: Both) and a `Roll` Number 1–6 (Update rules: a new value each turn; Resets every turn: On). Both reach the chat model as Internal state. ED only says how to read them, for example: when Roll + Boredom is 7 or more, the character starts something on their own this reply. The tracker counts and rolls; what the character does, and how, stays with the card.

07 is its own deliverable. Adding it to an existing card also re-outputs any file that must now explicitly interpolate those values or stop tracking them internally. Record 07 changes in 06's version log.

### 2.7 Computed fields

A field can be computed by the platform from other fields instead of judged by the state model. The panel describes these as "never lagging"; all four below were verified in play (Nov 2026). Use them for arithmetic and lookups, which the state model gets wrong: in testing it scored a message containing exactly one trigger word as zero.

| Panel setting | Field type | What it does |
|---|---|---|
| `How this field is set: Built from other fields` | Text | Rebuilds a line from other fields each turn, for example `{Trust Stage} · {Location}` |
| `How this field is set: Set from a number` | Text | Picks a named band from an ordinary Number or Meter (`up to 2: Wary`, `up to 5: Warm`, `above that: Close`). The source cannot be a computed field. Must be set in the editor (§2.8) |
| `Adds up from` | Meter, Number | Adds the listed fields' current values to this field every turn: a running total, not a plain sum |
| `When it fills up: Start over, and add 1 to` | Number | Goes back to 0 past its Max and adds 1 to another Number |

Two ladder patterns. A named stage cannot be computed from a computed total (see Limits), so pick by what the ladder needs:

- **Platform counts (exact progress):** a **change field** (Number, `Resets every turn` On; its Update rules say what this one exchange earns, such as "1 when the user keeps a promise made earlier; 0 otherwise") and a **total** (Meter with `Adds up from` the change field; Max is the cap). The state model judges one exchange, never a running total, so the total cannot jump. Card text reads the number (`{Trust}`) and the Scenario or ED says what each value allows ("at 4 or more she ...").
- **Platform names (a stage on the HUD):** a **total** the state model updates itself (Meter or Number, Update rules with a capped step such as "+1 when ..., never more than 1 per exchange, never down") and a **stage** (Text, `Set from a number` on that total, bands named as states). The stage always matches the number; the counting is the model's.

Use the first when exact pacing matters, the second when a named stage in the HUD matters. Either way each exchange's judgment stays small.

Limits:

- `Adds up from` adds the listed fields' current values every turn. A value that must also fall stays a model-updated field with a capped step in its Update rules.
- **Verified (Nov 2026):** `Set from a number` cannot read a computed field. The editor's source list left out an `Adds up from` Meter while listing plain Numbers (a plain Meter was listed in an earlier test). So change field → computed total → stage is not available; use one of the two patterns above. `Built from other fields` reading a computed field worked. `Adds up from` with a computed source is untested. The `Set from a number` step is always **manual UI setup after import** (§2.8).
- A computed field normally has no Update rules after setup; a Text stage imported as an ordinary placeholder temporarily carries `Keep the current value.` until `Set from a number` is installed manually.
- **Verified:** `Set from a number` evaluates its bands in the same turn its source changes, so the stage never lags the number. A computed field follows its sources' timing; whether one fed only by user-message fields is ready before the reply is untested.
- `Set from a number` works only after `How this field is set` is switched from `Not linked` and saved.

### 2.8 Import code

`Tracker options` → `Export` copies the panel's configuration as one line of JSON. `Import` accepts it on one line or pretty-printed over several lines, and nothing else: the box parses the pasted text strictly as JSON. Verified on a test card (Nov 2026):

```json
{"ourdreamTracker":1,"fields":[ ... ],"instructions":"<Tracking instructions>","userEditable":true}
```

| Key | Panel setting | Notes |
|---|---|---|
| `key` | none (internal id) | Unique; lowercase letters, digits, `_`. Custom keys are accepted. Prefix module keys (`scene_location`) |
| `label` | Name | Also the `{Name}` token |
| `type` | Type | Text `text`; Option `enum`; Option with Allow multiple `multi_enum`; Meter `meter`; Number `counter`; Yes/No `boolean`; Time `time` |
| `initial` | Start | String; a number for Meter and Number; `true`/`false`; `"HH:MM"` for Time; an array for `multi_enum` |
| `options` | Options | Array; Option only |
| `maxLength` | Max chars | Text only |
| `min`, `max` | Min, Max | Meter; Number has `max` only |
| `color` | Meter Color | Omit for Pink; `red`, `green`; Gradient exports as `purple` |
| `guidance` | Update rules | Omit on computed fields |
| `evidence` | Reads from | Omit for Both; `user`; `character` |
| `volatile` | Resets every turn | `true`, or omit |
| `visible` | Reader sees value | `true`, or omit to hide |
| `derived` | Computed (§2.7) | `{"kind":"template","pattern":"{Name A} · {Name B}"}` uses Names; `{"kind":"accumulate","from":["<key>"]}` uses keys |
| `rollover` | When it fills up | Omit for Stop at the top; `{}` for Start over; `{"carryTo":"<key>"}` to add 1 to another Number |
| `userEditable` (top level) | Reader can edit state | `true`, or omit |

Import behavior (verified):

- `Replace current tracker` replaces every field, the Tracking instructions, and `Reader can edit state` (off when the code omits it).
- `Add to existing fields` appends the new fields and **ignores** the code's `instructions` and `userEditable`. A field whose `key` already exists is **skipped** silently; the existing field stays.
- A `Set from a number` field (`"kind":"threshold"`) is **dropped on import**, even from a code the panel exported itself. Put it in the code as a plain Text field with Start and the Update rule `Keep the current value.`, then set it in the editor (After import in 06).
- Importing does not save the card; the user saves afterwards.

Writing the code:

- Deliver it as the 07 TXT holding nothing but the code, never as a `.json` file. Inline in chat it goes alone in a code block.
- **Copy the code only.** Any text pasted with it (a label, a note, a code-fence marker such as ```` ```json ````, an arrow) makes the Import box reject the whole paste with `That code is not a valid tracker` (verified Nov 2026). Because 07 holds only the code, the user copies the whole file.
- Pretty-printed is the default in the file; one line also imports.
- Valid JSON: double quotes around every key and string, no trailing commas, line breaks inside text written as `\n`. Do not put double quotes inside rule text; use single quotes or backticks.
- The order of the `fields` array is panel order.
- When code execution is available, run `python scripts/check_tracker_07.py <07_State.txt> --notes <06_Notes.txt>` before delivery; it checks that 07 holds only the JSON, schema/value shape, cross-field references, 06 table Name/Key/Type/Start and optional listed settings, unknown or computed threshold sources, and the save step. JSON key order is irrelevant; UTF-8 BOM is parsed with a warning (prefer BOM-free files for OD Import). A PASS checks the payload, **not** OurDream runtime or post-import persistence. Without code execution, recheck brackets, commas, and quotes field by field.
- The code and the 06 field table agree in every value; the user imports the code. The delivery chat includes **actionable instructions** without requiring the user to open 06; 06 preserves the longer reference copy.

Example (the platform-counts pattern: change field and total; nothing to set by hand):

```json
{"ourdreamTracker":1,"fields":[{"key":"trust_gain","type":"counter","label":"Trust Gain","initial":0,"volatile":true,"evidence":"user","guidance":"How much trust the user earns in this exchange: 1 when the user keeps a promise made earlier or protects her secret; 0 otherwise. Talking about trust, compliments and gifts earn 0."},{"key":"trust","type":"meter","label":"Trust","initial":0,"min":0,"max":10,"visible":true,"derived":{"kind":"accumulate","from":["trust_gain"]}}],"instructions":"Preserve values unless a field's Update rules change them. When evidence is ambiguous, keep the current value."}
```

## 3. Hybrid on OD

- Internal fields live in the namespaced hidden block.
- External fields live in the State Trackers panel. Their current values are automatically supplied to the chat model through OD's Internal state context; a `{Field name}` token in card text is resolved by the model, not the platform (§2.1).
- ED lists which fields are External so the chat model never writes them into its own block.
- A field appears in exactly one backend. Never mirror an External value into the Internal hidden block just because the chat model can see it.

## 4. Checks

- The Internal block template carries the character's name and contains no literal supplement placeholder.
- The read rule reads only this character's block; ED states the first-appearance rule and carry-forward rule.
- Every `[Scenario State: ...]` entry is Internal-only and addressed to a character name or to `all`.
- The Greeting ends with the initial **Internal-only** block when Internal state exists.
- Every External field is represented once in 07, has the intended Reads from / reset / visibility settings, and either has a field-specific Update rule or is a computed field with its sources named. At most three model-updated fields unless the user asked for more.
- 07 holds only the import code; the delivery message gives full setup steps, and 06 Notes keeps a matching `07 Setup` backup (Import with, field table, After import ending with save and first check). Validate with `scripts/check_tracker_07.py <07> --notes <06>` when possible; manually compare the entire field table with the code. The code uses unique keys (prefixed for added modules), and contains no `"kind":"threshold"`: those fields are set in the editor and listed in After import. Every `{Name}` token in a template or card text matches a field Name exactly.
- External values are not mirrored into the Internal block; `{Field name}` tokens appear only where a sentence needs the live value, each matching a field name exactly.
- No per-exchange step reads `Both` (it counts twice).
- No card text tells the character to print External values as a status block or HUD; every External Start is non-blank.
- A card meant for group chats routes by causal timing, not by who changed the fact: a value the current reply needs is Internal, or External reading only the user message when the state model can judge it reliably; post-response persistence/display/image values may be External even when the player or another character caused the change, because fresh history still informs the prose before the tracker settles. No card reads another card's External values. A card's External values reach only its own replies (verified Nov 2026); recheck before resting a load-bearing secret on that. Shared scene state has a single owner. Route-bound control state is Internal in the Scenario supplement; route-bound record/display state may be External with an `[Active External: <Name>]` line and an ED rule to ignore it otherwise (`state-tracking.md` §5).
- No field is owned by both backends.
