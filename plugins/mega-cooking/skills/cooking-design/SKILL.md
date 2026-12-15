---
name: cooking-design
description: Design playbook for mega-cooking runs, covering interfaces, websites, brand, slides and layouts. Holds what excellent design looks like, the lenses to diverge with, the angles to attack from, the judging rubric and how to verify. Load when a mega-cooking brief names cooking-design, or when orchestrating a mega-cooking run on a design task.
user-invocable: false
---

# Cooking: design

This playbook gives every agent in a design run the same idea of what good looks like. Read the section for your role, and the first two sections whatever your role.

## What exceptional looks like

Exceptional design has a point of view that comes from the subject and is carried through every decision. Someone looking at it can tell what it is for, what matters most on the screen, and that the same hand made every part.

- One clear idea behind the direction, statable in a sentence, that could not be swapped onto a different product.
- Hierarchy: the eye goes first to the most important thing, then the next, with no competition.
- A small system applied strictly: a type scale, a spacing scale, a restrained palette, a few components.
- Details finished: alignment, states, empty and error screens, the long name and the missing image.
- It works for the people using it: readable, operable by keyboard and touch, clear at small sizes and in poor conditions.
- Restraint. What is left out is a decision too.

## Where average output comes from

- Reaching for the current default look: the centred hero, the gradient, the three feature cards, the rounded everything. It reads as a template because it is one.
- Decoration in place of an idea: effects, illustrations and motion that do not serve the content.
- No hierarchy: everything emphasized, so nothing is.
- Ad hoc values: a new font size, colour or spacing wherever one seemed needed.
- Designing only the ideal state, with perfect content and a wide screen.
- Placeholder content. Design made around filler text fails when real content arrives.
- Ignoring the existing brand or design system when there is one.

## Lenses for divergers

- **The expected direction, done well** (control): the conventional pattern for this kind of product, executed with a strict system and finished details.
- **Challenge the framing**: question the screen, flow or format requested. Would fewer screens, a different medium or no interface serve the goal better?
- **Content first**: start from the real words, data and images. Let their shape set the layout.
- **Typography only**: carry the whole design with type, spacing and one colour.
- **From the subject's world**: take the visual language from where the subject lives (its tools, documents, materials, places) instead of from other software.
- **One strong move**: a single bold decision (scale, colour, layout, motion) with everything else kept quiet to support it.
- **Density**: for expert users, show far more at once than usual and make it scannable.
- **Subtraction**: remove until it breaks, then put one thing back.
- **The opposite of the category**: list what every competitor does visually and do the reverse where it helps the user notice and understand.
- **Interaction first**: design the feel of the main action (speed, feedback, flow) and derive the look from it.

A proposal contains: the idea in a sentence, the type choices and scale, the palette with values, the spacing system, the layout of the most important screen described precisely or built as a small prototype, how it adapts to a narrow screen, and one detail that shows the direction's character.

## Angles for critics

- **Idea**: is there one, and does it come from the subject, or would this design fit any product?
- **Hierarchy**: what the eye hits first, second, third, and whether that order is right.
- **System**: inconsistent sizes, spacing, colours, radii; components that do the same job two ways.
- **Usability**: can a new user complete the main task; what is unclear, hidden or slow.
- **Accessibility**: contrast, text size, focus order, target size, reliance on colour alone, motion.
- **Real conditions**: long text, no data, errors, loading, small screens, slow connections.
- **Template detection**: which parts are the default look of the moment and could be replaced by a decision.
- **Feasibility**: what is expensive or fragile to build for little gain.

## Rubric for judges

1. A clear idea that belongs to this subject.
2. Hierarchy and clarity: the main thing is unmistakable.
3. Consistency of the system.
4. Works for users, including accessibility and non-ideal states.
5. Finish: details resolved.
6. Where it departs from the category default, the departure makes it better for users. This criterion decides between designs that are otherwise equal; it never outweighs the five above.

## For builders

- Use the tokens in the build plan for every size, colour and space. If you need a value that is not there, report it instead of inventing one.
- Use real content. If you lack it, write realistic content of the right length and mark it as provisional.
- Build every state your unit can be in: default, hover, focus, active, disabled, loading, empty, error.
- Build narrow and wide layouts together.
- Follow the existing design system or brand where there is one.
- Look at the rendered result before reporting. A design that has not been seen has not been checked.

## Verification

- **Render and look**: open it at several widths, take screenshots, and compare with the build plan.
- **Task walk-through**: complete the main tasks as a new user and note every hesitation.
- **Accessibility**: contrast values, keyboard-only operation, focus visibility, labels, reduced motion.
- **Stress content**: longest plausible text, empty data, error responses, missing images.
- **Consistency audit**: list every distinct font size, colour and spacing value in use and flag strays.
- **Cold impression**: a verifier with no context says what the product is and what to do first after five seconds.

## Notes for the orchestrator

- Fix the tokens (type scale, palette, spacing, radii) and the shared components in the build plan before splitting screens among builders.
- When a prototype is cheap, ask divergers for one. Judges choose better between things they can see.
- Pair with `cooking-code` when the design is to be implemented, and have one verifier compare the implementation with the design.
