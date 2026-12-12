# Where the home's units in this composition come from

Office Worker sits on top of Home (the maintainer, 2026-12-09): its composition includes the home's packages as they
are. A composition has no inheritance, and the plugin is installed alone, so they are kept here as copies, never
changed here; a difference is a re-sync. certify.sh checks nina-narratives' own against $NINA_NARRATIVES.

| Units | From | At |
|---|---|---|
| devices, timers, music, habits, temperament, escalate, routines, told, shared/again.llp, shared/offers.llp, taste_domain.llp | nina-narratives devices/ | 36ddc0d |
| air, comfort, scenes, glow | nina-ha-plugin domains/ | f89b852 |
| agenda | nina-google-plugin domains/ | 7fbdb00 |
| iface/home.llp, iface/home.yaml, shared/home_world.llp, shared/live_map.llp, shared/home_map.llp | nina-household-plugin domains/ | 4ca0bca |
| ontology/ (its .llp files: her ontology, the security protocol and the pursuit with it; testdata/lights, the retired card kept for its tests) | nina-narratives ontology/ | 36ddc0d |

comfort/intent.yaml differs from nina-ha-plugin's below its `# --- handles` mark only: the studio's room words, from
world/office.map.json (nina-live catalog/world/gen_map.py's handles_block on that map).

The lights card and shared/scene_roles.llp are gone, as from the home (HOME-MODEL.md §10 step 7): her member devices
takes the devices by subject, and office_director routes ask_devices to it (scene_light_scope went: the exception
rides to the world).

shared/home_map.llp differs from the household's in one line: its members' type (`type domain`) also names the
office's own members (situations, commitments, attention, social, curiosity, self_model, persona).

No media member (the maintainer, 2026-12-10: the TV domain is gone from the home, a TV would be its own plugin; the
office drops it as the home did, the user 2026-12-12).
