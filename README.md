# Nina's personality

A plugin for [Nina](https://github.com/nina-ai-dev/nina-live): her personality, as one certified image of rules.
It carries no code and no process. It binds her to no place and gives her no role.

What is in it: her own five members (timers, music, habits, temperament, escalate) and her cognition's seven
(situations, commitments, attention, social, curiosity, self_model, persona), under one director, with attention as
her planner. No home is in it: a home's rooms and devices come from the plugins that provide them, and how she
behaves with them from the household plugin, whose image contains this one.

- `plugin.yaml`: `skill: composition:` names the image. Nothing in her config chooses among installed plugins: of
  those that bring an image, the widest runs (nina-live `app/binding.go`).
- `domains/`: the composition and its units, copies of nina-narratives `workspaces/personality` (certify.sh fails
  when one differs: they are copied again, never edited here), and the built image it ships
  (`domains/build/personality.image.v-<hash>`, one of `domains/image.golden`'s lines). `domains/ontology` is a link
  to nina-narratives' beside this checkout, never a copy.
- No day file: greeting whoever comes in is her own setting (her Settings card, off until turned on; nina-live
  `core/greet.go`), not a plugin's.
- `certify.sh`: its certification, run by `.github/workflows/certify.yml`.

It is one plugin on purpose: a personality split into parts is not one person. It ships with her by default and is
upgraded from the marketplace.

When her ontology or one of these units changes: copy the units again, rebuild, replace the shipped folder and its
name in `.gitignore`, and add a line to `domains/image.golden`.

Until 0.5.0 this repository was the Office Worker plugin (nina-office-worker, renamed nina-personality-plugin on
2026-12-19; GitHub sends the old address here), which bound her to a studio as its communication
assistant. Its image, with the home's members and these, is the household plugin's now (nina-household-plugin
`image/`), with its twelve chapter fixtures. Design: nina-narratives `methodology/PREMISES-AND-ROLES.md`.
