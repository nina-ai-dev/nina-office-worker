# Where the home's units in this composition come from

Office Worker sits on top of Home (the maintainer, 2026-12-09): its composition includes the home's packages as they
are. A composition has no inheritance, and the plugin is installed alone, so they are kept here as copies, never
changed here; a difference is a re-sync. certify.sh checks nina-narratives' own against $NINA_NARRATIVES.

| Units | From | At |
|---|---|---|
| timers, music, habits, temperament, escalate, routines, told, shared/again.llp, shared/offers.llp, taste_domain.llp | nina-narratives devices/ | e7e98d6 |
| lights, air, comfort, scenes, glow, shared/scene_roles.llp | nina-ha-plugin domains/ | 482928c |
| agenda | nina-google-plugin domains/ | fdd47aa |
| iface/home.llp, iface/home.yaml, shared/home_world.llp, shared/live_map.llp, shared/home_map.llp | nina-household-plugin domains/ | c854cc0 |
| ontology/ (its .llp files: her ontology, the security protocol and the pursuit with it) | nina-narratives ontology/ | e7e98d6 |

shared/home_map.llp differs from the household's in one line: its members' type (`type domain`) also names the
office's own members (situations, commitments, attention, social, curiosity, self_model, persona).

No media member (the maintainer, 2026-12-10: the TV domain is gone from the home, a TV would be its own plugin; the
office drops it as the home did, the user 2026-12-12).
