# Module: Progression and Pacing (shared v2026121301)

Shared module. An identical copy ships in ACA and SCB; edit both together.
Read it only when a card actually needs stage progression, deadlines, or a calendar. A card without stages needs none of this; never install a stage bar just because a card could have one.

## 1. Anti-rush: the job of every stage system

The model rushes: left alone it jumps to the next stage, the reveal, the confession, the ending, in one or two replies. A stage system exists to stop that, not to decide whether the player or the character drives. Both may drive; the pace is what gets guarded.

**Measure, then open.** Keep a measure of how far things have actually come, fed only by qualifying events: familiarity, control, truth points, trust, exposure, or whatever the card's progress really is. Each exchange earns a small capped step; the character behaving like the next stage, or saying the value changed, earns nothing (echo guard, `state-tracking.md` §1). **Keep the measure off the chat model where possible.** A chat model that holds the whole bar itself starts talking about it ("it's not time yet") and keeps steering the player toward the trigger. Prefer an external carrier: a separate tracker model, a computed field, a platform count. When the bar stays in the hidden block, make it impossible for the reply to cheat: judge each step from the player's message, never from how the reply turned out; cap credit per day; allow at most one stage per turn; set latches only from events that actually happened. A stack like that works without an external tracker. Otherwise keep the bar coarse and out of the narration (a few named stages, not a visible score), or do without one; never ask the chat model to judge its own progress freely.

**When the threshold is reached, the stage opens in one of these ways** (pick per stage; combine freely):
- **Character-triggered:** the character may now start the stage event herself, when the scene suits her. Self-driven characters work this way.
- **Natural:** the stage changes on its own once the threshold is met; what happens in it still follows the scene.
- **Player-triggered:** the stage needs a specific thing from the player (a question asked, a place entered, a choice made).
- **Time floor:** not before day N, or at most one stage per day or per scene, on top of any of the above.

**Who can feed the measure** is the check that catches rushing: the player's words or actions, a platform count or computed field, dice, a separate tracker model (on a platform with one, even an emotional judgment is a legitimate, scorable check), a world event on a carrier. A condition the character can satisfy alone (her own action or line, a private realization) opens in a single reply when used bare. It can still serve as a measure, as on a self-driven card, but only behind an extra gate the reply cannot move: at most N per day, a cooldown between steps, at most one stage per turn. A narrated time skip never counts unless the player asked for the skip.

Most cards need one or two of these guards. Stacking every one makes a heavy, slow card; add guards for the rush you actually expect.

A gate makes something available; it never schedules it.

## 2. Arc length

- **Default: short.** The main arc can be finished within roughly 100-200 turns, with story time counted in days or weeks. Many players never reach the later stages of a long card.
- Long arcs (months or years of story time) only when the author asks for one or the premise carries its own time skips (cultivation, sandbox, seasonal play). A very long design splits into several cards, each with its own motive.
- **How a day passes** is defined once when the card counts days: what ends a day (the player sleeping, a scene change to the next morning, an explicit skip) and what a skip does to pending state. Narration alone does not burn days toward a deadline.

## 3. Deadlines

- A dated world event (a project due, a visit, a return) may arrive on its date. When it arrives without the player's involvement, it resolves in the world: the relationship stage does not jump, and the player is not written as having acted, unless the author explicitly allows the card to write the player there.
- A "must advance by day N" rule ages world events, never relationship stages.

## 4. Conflicts with the player

When a pacing rule, deadline, or beat collides with what the player said or did, the card does not silently rewrite either. The player's decision stands; the rule waits or resolves without them.
