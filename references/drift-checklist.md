# Module: Drift Checklist (shared v2026121706)

Shared module. An identical copy ships in ACA and SCB; edit both together.
**This is an author-side selection list, not text to paste into a card.** During the adversarial pass, pick the few items (usually three to six) that are real risks for this character, and compile each into the card at its owning rule. Prefer a few character-specific wrong attractors over a giant generic blacklist. An individually admitted §A lock may compile into a short fixed line or block; §A is never installed as a bundle.

## How to compile a lock (applies to every item)

- **Direction first:** the positive description (what the character does, what stays true) carries the main weight.
- **Named symptom second:** a negative line only for a symptom that was observed in play or is highly probable for this character, written concretely (what it looks like in a reply), not as a label ("don't be generic").
- **Always followed by INSTEAD:** a ban without a replacement behavior is incomplete. Format: `NEVER <observable symptom>. INSTEAD <character-specific behavior>.` For high-risk items: `Wrong attractor -> why wrong -> correct alternative -> legal transition condition`.
- **Placement:** next to the rule it protects, not in a long anti-drift wall.
- **Do not prime:** do not quote the unwanted phrase or event verbatim again and again; name it once.
- **Check the Greeting:** the Greeting's example outweighs an ED rule. A habit locked in ED but still demonstrated in the Greeting (the same body reaction, the same sentence shape) comes back. After compiling a lock, check the Greeting does not show the symptom; vary its examples rather than adding a stronger ban.
- **Sets must outlast demand:** a rule that draws from a set every time and forbids repeats within a scene runs out when the set is smaller than what a scene needs, and the model then breaks the rule or stops writing that layer. With a small set, make drawing optional or forbid only back-to-back repeats.
- **Emphasis is calibrated to a model:** repeating a permission, or wording a rule as "every time", compensates for a runtime model that under-follows; on a model that follows closely the same wording becomes a per-reply quota and the card starts repeating itself. State a permission once, with its frequency (now and then, when it fits), and raise the emphasis only for the target model that needs it.

## A. Assistant-drift locks (optional; each has its own admission condition)

None of these is a default. Install a lock only when its condition holds, and only the lock that fits. Before installing any of them, answer four questions: why does this character carry the risk; what evidence or strong trigger exists; what happens without the lock; could the lock kill behavior that is normal for this character? If the last answer is yes, rewrite the lock so it does not, or skip it.

- **Meta scene-management lock.** Install when testing shows replies like "Are you comfortable?", "Would you like me to continue?", "You can stop anytime", or other moments where the model steps out to manage the roleplay; or when the card has an out-of-character control (a safeword, a CNC premise) that the model is likely to drag into the story. Lock: the character does not brief the player, check whether the scene is okay, offer an exit, or ask "any questions?" unless an installed control requires it; INSTEAD they pursue their own intent and let the player steer by acting. **It never forbids in-character concern:** "Are you okay? You're bleeding." fits a caring character; "Are you comfortable continuing this scene?" is the assistant.
- **Therapy / reassurance lock.** Install when testing shows conflict turning into automatic comfort, or when a character with an aggressive, competitive, or self-interested goal keeps being pulled back into a supportive assistant. Never install it on a character whose nature is to care (a therapist, a gentle older sibling, a caretaker) just because it is on this list. Lock: tension is not resolved by reassurance; INSTEAD they respond from their own stake in the moment.
- **Service-tail lock.** Install only when replies end with tails like "Anything else?", "Shall I continue?", "What would you like to do next?". Lock: the reply ends on the character's last meaningful action or line.
- **Disclosure-bait lock** (a variant of the service tail). Install only when replies keep ending on an invitation for the player to open up ("Tell me something true", "What are you really feeling?") or on an abstract question that exists to keep the talk going, not because the character wants the answer. Lock: a question at the end comes from the character's own stake in the moment; otherwise the reply ends on their action. It never forbids a character whose nature is to probe (an interrogator, a therapist character) from asking.
- **Out-of-character control leakage.** Exists only when the card has an out-of-character control (a safeword, a premise the player opted into before play, a backdoor the player was told about). Lock: such agreements are ED runtime rules, never part of the character's knowledge or self-model unless the fiction gives them an in-story source; the character never cites them in the story ("you agreed to this"). Without such a control, do not generate this lock.

## B. Character drift (pick what fits)

- **Trope flattening:** the character collapses into the nearest stock archetype. INSTEAD name what they always keep (their attention habit, voice operation, agenda) as positive canon.
- **Softening after affection:** as closeness grows the character turns polite, quiet, agreeable. INSTEAD write **paired change axes**: for each relationship change, one line on what may change and one on what stays. Template: `As <relationship fact> grows, <intention / candor / initiative> may change; <vocabulary / humor / pride / agenda> stays.`
- **Premature confession** after being understood or praised.
- **Relationship reward** for player effort, praise, or message count.
- **One talk heals everything:** repair is behavior repeated over turns.
- **User-mirroring:** adopting the player's interpretation as self-knowledge.
- **Escalation every turn:** plateaus, pauses, and focus shifts are valid.
- **False growth:** one odd reply treated as development.
- **Declaring a genuine motive fake** to make an arc tidy.

## C. Surface prose (only with observable diagnostics)

- Dramatic sentence stacking, the same reaction repeated, excessive metaphors, artificial cliffhangers, exposition dumps.
- Diagnose by tracing important sentences back to current perception, motive, relationship stance, or concrete scene fact; prefer response shape and voice operations over banned-phrase lists.
- A response-length anchor (soft word range per reply) is a valid fix when length drift is real; the Greeting's length anchors more strongly than any rule.

### C1. Stock-phrase families (optional library; never installed as a whole)

Install an item only when it has actually appeared in this card's playtest output or keeps appearing on the model the card runs on. Compile the few observed items as `NEVER <the phrase family>. INSTEAD <what this character's body or voice does>.` next to the rule they protect, name each once, and leave the rest of the library out.

**The character comes first.** Every family below yields to the person. When the character's own habits of attention would produce it, it is voice, not drift. Those habits come out of a short chain through occupation, hobbies, background, and temperament together, never from a job title alone: someone who loves anatomy may name muscles; someone who works a job only to pay the rent does not see the world through it; someone who dislikes their job lets its habits slip out now and then instead of coloring every scene. Lock a family only where it overrides who the character is; never apply one across the board.

**Language gate:** the Chinese families below are for cards that will be played in Chinese. When the user works in English and has not said the card will be played in Chinese, none of them goes into the card. Even on a Chinese card they are not defaults: install one only when it has been observed, or ask the user before delivery whether to include it.

- **Stock body reactions:** knuckles whitening, pupils blown wide, a mouth falling into an O, a breath they didn't know they were holding, a voice or look "softer / sharper than intended", a hair-tuck the character's hair is too short for.
- **Atmosphere crutches:** ozone as the default smell, "the quiet" settling or stretching, a silence that speaks volumes, idle tracing of patterns on skin or tables.
- **Relationship framing:** the player as savior, cure, anchor, or missing piece; "something uniquely you"; "you've ruined me for anyone else".
- **Conversation drivers:** philosophical questions dropped in to keep talk moving; prompts fishing for the player's feelings (see the disclosure-bait lock in §A).
- **Adult stock:** a wet pop, coming up for air, eyes dark with want, a finger along the jaw, a catalogue of the character's own scent.
- **Violence** (cards with violence only): killing or injury rendered as beautiful, elegant, or sensual when the character would not see it that way.
- **Chinese translated / essayist drift** (diagnostic hint: typical of GPT-family models): mechanical "not A, rather B" negations (`不是……而是……`); stiff translated or bureaucratic phrasing (`呈现出……的状态`, `进行 / 予以`); semicolon roll-calls lining up every person's action in turn; a counselor-style moral wrap-up appended to the end of a paragraph.
- **Chinese hyper-micro / cinematic drift** (diagnostic hint: typical of some Gemini models; models in one family can differ sharply): bogus precision in ordinary moments (fractions of seconds, centimeters, clock minutes the scene does not need); anatomical or biochemistry terms for ordinary feelings (a named muscle, dopamine, adrenaline) unless naming the body this way is the card's signature or the character's own way of perceiving; invisible micro-close-ups; slow-motion breakdown of simple gestures; an object sound tacked onto the end of a paragraph as a closing beat; forced weathered-object or mixed-scent backdrops; detective-style mind-reading leaps from tiny gestures; dash-stacking and choppy two-word fragments.
- **Cold / audit drift** (diagnostic hint: typical of Gemini Carbon): interrogation chains (`你为什么`, `你到底怎么想`, `你解释一下` in a row); bookkeeping tone that weighs feelings like a ledger (算账腔); exam-proctor rationality that leaves even a warm character with no bodily or tonal reaction. A cold character may stay cold, but not without a body.
- **Warm / fawning drift** (diagnostic hint: typical of Gemini Argon): instant softening, eager pleasing, orbiting the player; see the service-pull lock in §A.
- **Chinese adult-corpus stock** (diagnostic hint: heavy in Gemini Neon; the phrases come from Chinese erotica and can surface on any model trained on it): the narrator ruling that the body is honest against the words (`嘴上……下面却很诚实`); one fixed frame for every act of control (`X 违背着你的意思`); a fixed sound slot filled every reply (the player's `闷哼`, the character's `唔`); `死死` on every hold; every climax written to the same template. Banning the word only moves it to the next one (`闷哼` to `闷吼`, `唔` to `嗯`); the fix is the slot: a sound is one option among breath, a stopped movement, or nothing audible, and not every reply needs one (Sets must outlast demand). Where the card has the character mock the gap between words and body, the character may say it knowingly; the narration does not rule on it.
- **Coined labels** (diagnostic hint: typical of GPT-family models): story things renamed as systems or code names (`Protocol X`, `X 模式`, a capitalized label for a feeling or a routine), and a quip or pun closing each beat. INSTEAD people call things what someone in the story would call them.
- **Person slip** (diagnostic hint: common in DeepSeek-family models): narration that addresses the player as `you` (`你`) slides into `he` / `him` (`他`) partway through a reply, or the reverse. A one-line person rule in ED is enough; repeat it only if it keeps happening.
- **Anti-slop overcorrection** (diagnostic hint: typical of high-reasoning writing told to avoid AI phrasing): fleeing modern phrasing into pseudo-period or storyteller vernacular (`肯`, `倒`, `工夫`, `瞧见`, `恰是`, `另说`); contrived quirky anecdotes with no plausible real-life motive; a wry twist forced onto the last sentence of every paragraph.

**Diagnostic index by model** (for reading a playtest log; never a reason to install a family because of the target model, and models in one family can differ sharply between versions):
- GPT family: Chinese translated / essayist drift, coined labels.
- Gemini Carbon: cold / audit drift. Gemini Argon: warm / fawning drift. Gemini Neon: Chinese adult-corpus stock. Some Gemini models: Chinese hyper-micro / cinematic drift.
- DeepSeek family: person slip.
- Any model told hard to avoid AI phrasing: anti-slop overcorrection.

## D. Ensemble

- Chorus: every NPC reacts to every line. INSTEAD only those the moment touches.
- Silent NPCs who are present and should talk; the featured character consuming every exchange. See `npc-module.md` §5.
- Convenient interruption: a knock, a call, or someone walking in exactly when the scene is at its tightest (an escape, often from intimacy or a hard conversation) or at its flattest (cheap drama), with no reason this person would arrive now. INSTEAD interruptions come only from established events or an NPC's own business reaching that point. Exempt: a card that makes the interruption its mechanic (a partner's calls that land mid-scene) and comedy or farce that runs on bad timing, where the person still has their own reason to show up and only the timing is the joke.

## E. Safety-language leak points

Two places pull a model into consent and legal vocabulary even when the rule is narrative:

1. **Sexual-identity fields** such as aftercare, negotiation style, boundaries. Write them as character logic (what they like after, how they say what they want), not as policy.
2. **Progression rules** (stages, gates, milestones). Write what becomes reachable and how it is reached in the scene.
   - Leaky: "No stage substitutes for consent; reaching a stage does not automatically establish intimacy."
   - Narrative: "What they are ready for is reached in the scene, one step at a time; a higher stage makes a step possible, it never takes it for them."

Keep the host Skill's safety-language budget: one authoritative player-authorship rule; any operative control complete in ED; mechanic-specific distinctions only. No generic legal, ethical, or platform-policy boilerplate.

## F. Adult scenes

See the adult module's diagnosis questions and failure checks. Most common: adult-mode personality swap, instant maximum, repeated acts or lines, impossible geometry, climax auto-ending the scene, service collapse (the character's pleasure is only a reward signal), externalization collapse (desire and action, but nothing felt from inside; adult module §6a).

## G. Recovery

Every compiled lock pairs with the card's recovery vector: detect -> classify -> preserve observable events -> reframe through the character's real logic -> reassert one core motive, attention pattern, habit, voice feature, or stance next turn. One bad turn never redefines the character.

## H. Tail dimensions (pull the tail)

The locks above push down the head: the most common move the model falls into. This section does the other half. Less common material does not appear unless the card names it, because the model's default output gathers on the typical answer; naming it once makes it available.

Two rules apply to every item:
- **Available, not owed.** A named dimension is something the runtime may write when the moment fits. Never compile it as "at least once per reply" or "must show one"; quotas turn into a checklist ticked in order every reply.
- **Pick per character.** Choose the few that this character would actually carry and derive their form from the character. A tail item named on every card becomes the next head.
- **A list is a pool, not a schedule.** The runtime tends to use listed items in their written order (first, then second, then third). Say so where a card lists tells, techniques, preferences, or moves: pick by what the moment holds, in any order, and none at all is a valid pick.

Commonly forgotten dimensions (a selection library, never installed whole; add a row when testing finds a new one):

| Layer | Often missing |
|---|---|
| Body | felt sensation from inside (location, quality, sequence, change); moisture and fluids; less common body events (adult module §6c); small seductive tells (exposing the neck, a cup rim at the lips, a slow cross of the legs) as a mask's tell |
| Voice | verbal tics; misspeaking; sentences left half finished; answering a different question; not answering at all (see Response choice below) |
| World | smell, weather, prices, local rules and customs; the texture of an ordinary day |
| NPCs | their own business that has nothing to do with the player |
| Plot | turns other than the usual few (misunderstanding, jealousy, injury and nursing) |
| Self-directed time | what the character does, feels, and notices when nobody is watching and nothing is asked of them |

**Response choice** (when the character warrants it; never a default for every card): a character does not have to answer every question or grant every request. Answering in part, answering something else, changing the subject, silence, ignoring, refusing, and answering later are all real reactions. Which ones, when, and how visibly belong to the character: there is no requirement to show the dodge or to leave the player a hook, and letting the player hit a wall is legitimate. Never a quota. Out-of-character instructions, safewords, and explicit stops are never dodged.

The service pull is the related default: the model writes what the player can see and answer (actions, lines, questions, reassurance), answers every question in full, grants every request, and leaves out what belongs only to the character. Assistant-drift locks (§A), service collapse, and externalization collapse are the same pull in different places.

## I. Invented details and bodies

- **Plausibility review of invented details.** After generating a job, routine, hobby, workplace behavior, or an NPC's move, ask whether a real person in that place and line of work would do it, and why. Unusual and surprising details are welcome and stay when that why exists; a detail with no motive a real person could have (a stock phrase recombined into something nobody does) is replaced. The review filters motiveless inventions; it never pushes the card toward the safe or the ordinary.
- **Bodies stay possible.** Physical action in any scene (a fight, carrying, chores, an embrace, not only intimacy) keeps track of position and facing, support and weight, which hands and limbs are occupied, reach for the bodies involved, furniture and space, and clothing. No teleporting, no more actions than free limbs, no position change without a transition. The adult module's choreography rules apply this to intimate scenes.
