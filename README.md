# Office Worker

Nina's studio role from Volume II. Installing this knowledge plugin supplies the office director, seven cognition specialists and the office's charter, map and task scope. The role bindings are declared in plugin.yaml.

The twelve chapter fixtures and map originate in nina-narratives at 76428e6. The cognition units, member bridges and office consent director are from its interactive-dialogue revision 06056a0; the ontology is its ontology/ at e7e98d6 (domains/SOURCES.md). Build the semworld-step helper in the SITL checkout at 06ecb36 (nina-narratives PR 19), set NINA_NARRATIVES to it, and run ./certify.sh with METISC and METIS_PY set to the pinned toolchain. Each chapter checks its own positive and negative expectations, including the injected cross-incarnation report.

Since 0.3.0 the studio has its radio: the office composition takes the persona's own music member (nina-narratives
workspaces/persona/domains: music/, shared/place_world.llp, shared/offers.llp, iface/place.llp, taste_domain.llp),
included as it is. Those files are copies only because the plugin is installed alone; certify.sh fails when one differs
from the persona's, so they are copied again, never edited here. The office fills the place's capacity
(domains/shared/place_capacity.llp: its own capacity and the place's modes). Its own scenarios (scenarios/premises/)
run after the chapters: office-radio checks that the radio's requests reach the music card and its rules (and, since
0.4.0, that the light and the room's temperature reach the home's cards).

From 0.3.0 to 0.3.1 the office admitted the tuya plugin for its sensors only and refused its tuya_control; 0.4.0 undoes
that (below).

0.4.1 admits the search plugin: her web search is a tasks' tool, and since nina-core it comes from that plugin
(pero lost her web search on 2026-12-10, moving off Docker, where it was her core's own).

0.4.2 ships its built composition again (domains/build/office.image.v-78fbf5a3b56d, image.golden's; built from
these domains by metisc at metis-lang adc3080, its lock's build paths made neutral): after 0.1.0 it had left the
repository, and a machine with no compiler could run no newer office (its home controls were disabled). A change
of the rules: rebuild, replace the folder and its name in .gitignore, with image.golden. certify.sh makes the
lock's paths neutral itself whenever it ends (scripts/build_paths.py), and CI fails on a home path (/home/, /Users/)
in any tracked file under domains/build.

0.4.3 re-syncs every unit SOURCES.md lists after the home's step 7 (HOME-MODEL.md §10): her member devices in
place of the lights card, office_director routing ask_devices to it. It ships domains/build/office.image.v-c87060a7152b
(built by metisc at metis-lang 1728d03; its lock's build paths made neutral as in 0.4.2: /build/office-worker/domains,
/build/metis-lang/iface).

0.4.4 re-syncs the agenda unit from nina-google-plugin e360b5e: a write that did not reach the calendar or list is
said without naming Home Assistant ("It did not reach {C}, so it is not done."). It ships
domains/build/office.image.v-f204ed9fc1db, built and made neutral as 0.4.3's.

0.4.5 re-syncs the agenda unit from nina-google-plugin 85b4cbf (0.15.5): an event of hers that repeats is asked about
("Just this one, or all of them?", the person's answer in the scope slot), and a calendar she may only read is said
("That calendar is read-only for me, so I can't take it off."). It ships domains/build/office.image.v-ecdc4d9bba7d.

0.4.7 re-syncs her ontology from nina-narratives 2c97de3 (one tree: her units in behavior/ and policy/, her class tree as
the united vocabulary's sub_class), and carries what her host reads of it: ontology.llp and all it includes,
provides.yaml and classes/above.tsv (0.4.6's copy had her rules only, so a class of the united vocabulary named by a
plugin was not judged as one of hers here; scripts/sync_ontology.py copies it, certify.sh checks it). Built by
metis-lang 12c19ce; needs nina-live with core/units.go and metis-runtime 4a0e51b or later (they find her units in
their groups). It ships domains/build/office.image.v-cf01f4802ca9.

Unreleased: **no copy of her ontology** (the user, 2026-12-15: "office's ontology copy - eliminated, treated as bug";
0.4.8's copy lacked her agency's newest rules, and every yes in the office was refused). domains/ontology is a link to
nina-narratives' ontology/ beside this checkout (as nina-live's catalog/domains links its devices/), and the director
includes ontology/ontology.llp. Where nina-core runs there is no compiler, so the image still ships built; nina-live
reads her own ontology, never the plugin's, and refuses an office image whose ontology units are not hers
(nina-live fix/office-ontology-hers). image.golden holds one line for each nina-core it is certified with
("<hash> nina-core …"): pin per nina-core, so a nina-core whose ontology changed refuses the office loudly until a
release of this plugin certifies it. Needs nina-live with that change. It ships domains/build/office.image.v-18a9e4b908df
(nina-narratives a426a60).

## On top of the home (0.4.0)

Office Worker sits on top of Home (the maintainer, 2026-12-09): the two are orthogonal. Sensing and building
management are the home's skills here as in a house: the composition includes the home's packages as they are
(domains/SOURCES.md says where each comes from) beside the office's own members, under one director. The studio's
rooms and devices come from the home's providers' discovery (`binds.map: discover`); any plugin that provides the
home is admitted with it, so `binds.tasks.plugins` lists only the office's own. The 0.3.0 workaround is gone: Tuya is
not listed, `tuya_control` is not refused, the hall has no special words, and the charter no longer says there is
no house. A device deed is decided as at home: by the home's rules, the studio's principals and her ontology.
Needs nina-live 35dbacf or later (a composition on top of the home admits its providers); a studio with no home
provider, or one with a single light (its map discovered from the provider's devices alone), needs nina-live's
office/home-0.4.0 (76e4e10) and metis-runtime c4b8c0a: with them she says plainly what the studio does not have.
nina-live `scripts/harness/office.sh` runs the office on localhost with `HOME_PROVIDER=fake` (an invented studio:
a thermometer and a light) or `none`.
