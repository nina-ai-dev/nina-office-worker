# Office Worker

Nina's studio role from Volume II. Installing this knowledge plugin supplies the office director, seven cognition specialists and the office's charter, map and task scope. The role bindings are declared in plugin.yaml.

The twelve chapter fixtures and map originate in nina-narratives at 76428e6. The cognition units, ontology, member bridges and office consent director are from its interactive-dialogue revision 06056a0. Build the semworld-step helper in the SITL checkout at 06ecb36 (nina-narratives PR 19), set NINA_NARRATIVES to it, and run ./certify.sh with METISC and METIS_PY set to the pinned toolchain. Each chapter checks its own positive and negative expectations, including the injected cross-incarnation report.

Since 0.3.0 the studio has its radio: the office composition takes the persona's own music member (nina-narratives
workspaces/persona/domains: music/, shared/place_world.llp, shared/offers.llp, iface/place.llp, taste_domain.llp),
included as it is. Those files are copies only because the plugin is installed alone; certify.sh fails when one differs
from the persona's, so they are copied again, never edited here. The office fills the place's capacity
(domains/shared/place_capacity.llp: its own capacity and the place's modes). Its own scenarios (scenarios/premises/)
run after the chapters: office-radio checks that the radio's requests reach the music card and its rules, and that a
light reaches no card.

The office admits the tuya plugin for its temperature and humidity sensors (tuya_devices, read only) and refuses its
tuya_control (binds: tasks: refuse, nina-live's binding): no device deed in the studio.
