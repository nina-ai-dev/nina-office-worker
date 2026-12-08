#!/usr/bin/env bash
# certify.sh: the Office Worker's certification: the persona's units it reuses checked byte-equal with nina-narratives',
# its image built and compared with image.golden, Volume II's twelve chapter fixtures through nina-narratives' SITL
# (NINA_NARRATIVES: its checkout; METISC: the pinned compiler), then the premises' own scenarios (scenarios/premises:
# the radio), each with the cards its utterances must reach.
set -euo pipefail
cd "$(dirname "$0")"
: "${METISC:?set the pinned compiler}" "${NINA_NARRATIVES:?set the SITL checkout}"
# The persona's own units, reused (composition has no inheritance: the office's music member is the persona's, included
# as it is). Kept as copies, since the plugin is installed alone; never changed here: a difference is a re-sync.
persona="$NINA_NARRATIVES/workspaces/persona/domains"
for unit in music/music.llp music/intent.yaml music/bridge.yaml shared/place_world.llp shared/offers.llp \
            iface/place.llp taste_domain.llp; do
  cmp -s "domains/$unit" "$persona/$unit" || { echo "certify: domains/$unit differs from the persona's ($persona/$unit): copy it again" >&2; exit 1; }
done
step="$NINA_NARRATIVES/sitl/semworld-step"
[ -x "$step/semworld-step" ] || (cd "$step" && go build -o semworld-step .)   # the world fold the SITL runs
report=$(cd domains && METIS_HOME="$PWD" "$METISC" build .)
grep -Fx "image office v-$(cat domains/image.golden)" <<<"$report"
fixtures=(scenarios/cognition/office-*.yaml)
test "${#fixtures[@]}" -eq 12
for fixture in "${fixtures[@]}"; do
  "$NINA_NARRATIVES/sitl/run.sh" "$PWD/$fixture"
done
runs=$(mktemp -d)
trap 'rm -rf "$runs"' EXIT
for scenario in scenarios/premises/*.yaml; do
  "$NINA_NARRATIVES/sitl/run.sh" "$PWD/$scenario" --out "$runs"
  "${METIS_PY:-python3}" - "$scenario" "$runs" <<'EOF'
import json, sys, yaml
from pathlib import Path
sc = yaml.safe_load(Path(sys.argv[1]).read_text())
summary = json.loads((Path(sys.argv[2]) / ('%s-s%d' % (sc['scenario'], sc.get('seed', 1))) / 'summary.json').read_text())
said = {u['text']: u for u in summary.get('utterances') or []}
bad = []
for want in sc.get('cards') or []:
    u = said.get(want['text'])
    if u is None:
        bad.append('%r: never heard' % want['text'])
    elif want['atom'] is None and (u['atom'] is not None or not str(u.get('why')).startswith('no card')):
        bad.append('%r: reached %s %s, and no card should take it' % (want['text'], u['member'], u['atom']))
    elif want['atom'] is not None and (u['member'], u['atom']) != (want['member'], want['atom']):
        bad.append('%r: reached %s %s (%s), not %s %s' % (want['text'], u['member'], u['atom'], u.get('why'), want['member'], want['atom']))
if bad:
    sys.exit('%s: %s' % (sc['scenario'], '; '.join(bad)))
print('%s: %d utterances reached their cards' % (sc['scenario'], len(sc.get('cards') or [])))
EOF
done
