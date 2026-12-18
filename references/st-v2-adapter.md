# Module: SillyTavern Character Card V2 Adapter (shared v2026121706)

Shared module. An identical copy ships in ACA and SCB; edit both together.
Load only when the target is SillyTavern or another frontend that imports Character Card V2. The card's design does not change; this module only says where each piece goes and how hidden state is carried.

## 1. Deliverable

- One V2 JSON file (`spec: "chara_card_v2"`, `spec_version: "2.0"`, fields under `data`, with the V1 fields mirrored at the top level for older importers), plus `06 Notes` as usual. SillyTavern imports JSON directly; PNG cards with embedded data are not produced here.
- Build it with `python scripts/build_st_v2.py --dir <card_dir> --name "<Character Name>" --out <card.json>` where code is available: hand-written JSON breaks easily on long escaped text. Without code, write the JSON directly and check it parses.
- The plain-text 01–05 files are delivered too only when the user asks (they are also the better form for pasting into a chat client that has no card import).

## 2. Field mapping

| Card piece | V2 field | Notes |
|---|---|---|
| Character name | `name` | |
| 01 APD | `description` | the persona the model reads |
| 02 ED | `system_prompt` | after `{{original}}` by default, so the user's own main prompt is kept; see §3 |
| 03 Scenario | `scenario` | |
| 05 Greeting | `first_mes` | further openings go to `alternate_greetings` |
| 04 Intro | `creator_notes` | shown to the player, not sent to the model |
| (none) | `personality` | left empty |
| (none) | `mes_example` | left empty; the Greeting is the style anchor. Example dialogue only on request |
| 08 Personality (OD) | split by content | character material into APD, runtime rules into ED; never into V2 `personality` because of the shared name |
| 06 Notes | not imported | author-side record |
| 07 State | not imported | see §4 |

Same-name traps: V2 `description` is the persona (APD), not a public blurb; V2 `personality` is not OD's Personality field.

Names: write the character's own name in plain text. `{{char}}` is optional (it matters for shared lorebooks, presets, and group chats, not for a single card). Keep `{{user}}` wherever the source card uses it. Other OD-only conventions and OD image footers are dropped unless the user wants them.

## 3. Where the ED takes effect

- The card's `system_prompt` replaces the user's main prompt only while the user's "Prefer Char. Prompt" setting is on. `{{original}}` inside it re-inserts the user's own main prompt, so a preset's main prompt is not silently lost.
- Heavy presets can blank or bypass the main prompt. If play shows the ED is not reaching the model, rebuild with `--ed-in-description` (ED appended to `description`, which every standard prompt layout sends) and record the choice in 06.
- `post_history_instructions` stays empty by default. A short reminder of the few rules that drift most may go there when testing shows the need; instructions low in the context weigh heavily, so keep it to a few lines.

## 4. State on SillyTavern

- SillyTavern has no built-in external tracker. Extension trackers exist, but whether a player installed and configured one is unknown, so the external-tracker gate answers no: Internal state only, no 07.
- Carrier: the hidden state block keeps every rule of the internal backend (owner name, read rule, carry forward, the Greeting initializes it; `od-state-adapter.md` §1) but uses a folded block instead of an HTML comment:

  ```
  <details data-sloth-state="1">
  <summary>◇</summary>

  [State: <Character Name>]
  Key: value
  Key: value
  </details>
  ```

  The reply text, block included, is what goes back into context next turn; the fold only hides it from the player's eye.
- When converting an existing OD card, rewrite the block template and read rule in ED and the closing block of the Greeting to this form; the builder script warns when an HTML comment block is left.

## 5. Test before calling it done

Import the JSON into SillyTavern and play a few turns: the card imports without errors; the folded block folds; the next reply carries the previous block's values forward; the ED's behavior is visible (if not, check "Prefer Char. Prompt" and the preset, then fall back per §3). Record the result in 06. Never claim the card is tested on SillyTavern without this run.
