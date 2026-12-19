# Where these units come from

Every file here but `image.golden`, this page, the `ontology` link and `build/` is a copy of nina-narratives
`workspaces/personality/domains` (links followed), kept as copies because the plugin is installed alone. Never
changed here: a difference is a re-sync, and certify.sh fails on one.

| Units | From |
|---|---|
| composition.yaml, capacity.llp, shared/place_capacity.llp, director/ | nina-narratives workspaces/personality/domains |
| timers, music, habits, temperament, escalate, iface, shared (the rest) | nina-narratives workspaces/persona/domains (her core's) |
| situations, commitments, attention, social, curiosity, self_model, persona | nina-narratives workspaces/personality/domains (Book II's) |
| *_domain.llp, interfaces | nina-narratives cognition/ and devices/ |
| ontology: **a link, never a copy** | nina-narratives ontology/ beside this checkout; where nina-core runs, nina-live reads her own and checks this image's ontology units against hers |

The image built here (v-1fa01df01646) and the one nina-narratives certifies from the same files
(workspaces/personality, v-5f781c394ca2) are the same rules: every member's compiled program is the same. Their
hashes differ in the five core members' source keys only, which take in where a file was read from (links there,
copies here).
