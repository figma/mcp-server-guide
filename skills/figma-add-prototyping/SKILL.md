---
name: figma-add-prototyping
description: "Load alongside figma-use whenever creating, editing, or removing native Figma prototype interactions, including wiring click-through flows, navigation, and component states. Inspect broad flows with get_interaction_context in overview mode and focused subtrees in detail mode. Use getInteractionsAsync, createInteractionAsync, updateActionAsync, and removeInteractionAsync in use_figma for wiring screens, navigation, triggers, actions, overlays, scrolling, variables, conditions, and prototype transitions."
disable-model-invocation: false
---

# Add prototyping

Load [figma-use](../figma-use/SKILL.md) before calling `use_figma`; it provides the foundational
Plugin API rules.

**Always pass `skillNames: "figma-add-prototyping"` (comma-separated alongside `figma-use`) when
calling `use_figma` for prototyping work.** Logging only.

Use `use_figma` for all Plugin API reads and edits in this workflow. Read the
[Interactivity API reference](references/interactivity-api.md) before writing Interactivity code.
It contains the complete core API types and argument shapes.

Use `get_interaction_context` for standalone inspection.
Use the Interactivity API for prototype interaction reads and edits in `use_figma`:
`getInteractionsAsync`, `createInteractionAsync`, `updateInteractionAsync`,
`insertActionAsync`, `updateActionAsync`, `replaceActionAsync`, `removeActionAsync`,
`moveActionAsync`, and `removeInteractionAsync`.

The Reactions API is not available in this runtime. Do not read, probe, or write `reactions` or
`setReactionsAsync`, even if another typings file advertises them.

## Plan the flow

Understand the intended experience before writing interactions. For each connection, identify:

- the node that receives the interaction;
- the trigger;
- the ordered actions;
- any destination, overlay, variable, or condition; and
- the requested transition behavior.

For multi-screen work, outline the connections as:

`source → trigger → action → destination`

If the requested flow includes a temporary state, implement its transition to the intended next state
in the same edit. Use existing controls that work in that state, or an automatic transition implied
by the request. Hidden or unreachable click targets don't count as a way forward.

Whether the request is broad or focused, add controls, shortcuts, or navigation only when the
requested behavior requires them.

A navigation destination must resolve to a different top-level frame on the same page. The
interaction source may be nested inside its source frame.

Prototype transitions, including Smart Animate, belong here. A request may
also involve standalone timeline motion; load `figma-use-motion` as well when keyframes, animation
styles, or editable Motion timelines are part of the requested result.

Use the task requirements and design to identify which state belongs to an ongoing user activity
and which actions change or reset it. Preserve that state across navigation that continues the
same activity; initialize fresh state when a new activity begins.

Use runtime arithmetic expressions for numeric state updates and derived values. Do not enumerate
possible numeric values with conditionals when the same behavior can be expressed as a formula.
Keep numeric calculations separate from display formatting; formatting limitations should not turn
calculations into per-value lookup tables. Use conditionals for bounds and genuinely different
behavior.

### Trigger caveats

- **On Press**: When wiring a component’s press states and hover is present, ensure both Default → Pressed and Hover → Pressed interactions are present, so pressing directly from Default works.

### Action caveats

- **Navigate to**: when wiring a navigate action for a shared component, consider diverging entrypoints and destinations from different instances.
- **Go Back**: intermediate screens or automatic navigation can prevent exiting a feature. Use only
  when the previous history entry reaches the intended result; otherwise use Navigate to.
- **Close overlay**: requires content opened as a native overlay; styling a screen as a modal does
  not suffice.

## Inspect existing interactions

Read the existing Interactivity data from each source before making changes.

Use the narrowest interaction read that answers the task.

For focused wiring, inspect the source and required target only. Expand only to resolve ambiguous intent; ask if these remain ambiguous.

- For broad requests where the interaction sources are unknown, call `get_interaction_context` in
  overview mode on the relevant subtree first.
- For focused work on a known source or subtree, call `get_interaction_context` in detail mode
  directly.
- Before mutating an existing interaction, call `get_interaction_context` in detail mode on its
  affected subtree. Preserve the interaction ID, ordered actions, and unrelated fields.
- After overview identifies interactions to change, call `get_interaction_context` in detail mode
  only on those affected subtrees.

Use interaction IDs to distinguish existing behavior from new work.

- Update supported actions in place with
  `updateActionAsync({ interactionId, index, patch: { actionType, ...changes } })`, preserving the
  interaction ID and unrelated fields.
- Preserve interactions the user did not ask to change.
- Avoid accidental duplicates. If the requested connection already exists, keep it; copying that
  behavior to another node is a distinct interaction and should be created there.
- Do not overwrite interaction data that cannot be interpreted safely.
- If a trigger or action is `UNSUPPORTED`, say the API cannot currently describe it. Do not treat
  it as missing, invalid, or legacy data.

## Build the prototype

Apply the planned interactions through the Interactivity API, preserving action order and all
user-specified transition behavior.

When defining a variable whose unit could be ambiguous, include the unit in its name.

Interactivity requests may require supporting design edits to realize the requested behavior. Make
those edits as part of the same task when implied, while preserving unrelated design by default.

## Review the result

Read back the interactions you changed; a screenshot alone cannot verify prototype wiring. Confirm
the semantic result:

- the intended source responds to the intended trigger;
- actions occur in the intended order;
- navigation or overlays reach the intended screen;
- transition choices, timing, and easing match the requested feel; and
- existing interactions that should remain are still present.

When confirmation is needed, inspect the returned interaction or use `getInteractionsAsync` in the
edit script. Use `get_interaction_context` only when a separate follow-up read is warranted.
