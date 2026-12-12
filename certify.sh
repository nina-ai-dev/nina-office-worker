#!/usr/bin/env bash
# certify.sh: the Office Worker's certification: the persona's units it reuses checked byte-equal with nina-narratives',
# its image built and compared with image.golden, Volume II's twelve chapter fixtures through nina-narratives' SITL
# (NINA_NARRATIVES: its checkout; METISC: the pinned compiler), then the premises' own scenarios (scenarios/premises:
# the radio, each utterance with the card it must reach; arrival, each occasion with what her rules say).
set -euo pipefail
cd "$(dirname "$0")"
: "${METISC:?set the pinned compiler}" "${NINA_NARRATIVES:?set the SITL checkout}"
# The home's units, reused (composition has no inheritance: the office sits on top of the home, whose packages are
# included as they are; domains/SOURCES.md says where each comes from). Kept as copies, since the plugin is installed
# alone; never changed here: a difference is a re-sync. Checked here: nina-narratives' own (the providers' packages are
# links to sibling checkouts there, absent in CI).
home="$NINA_NARRATIVES/devices"
for unit in timers/timers.llp music/music.llp music/intent.yaml music/bridge.yaml habits/habits.llp routines/routines.llp \
            told/told.llp escalate/escalate.llp shared/again.llp shared/offers.llp taste_domain.llp; do
  cmp -s "domains/$unit" "$home/$unit" || { echo "certify: domains/$unit differs from the home's ($home/$unit): copy it again" >&2; exit 1; }
done
# Her ontology, the same: one ontology and one security protocol for every premises (the user, 2026-12-12: the office
# has no consent mechanism of its own). Each of its rule files is a copy of nina-narratives' ontology/, none added.
mine=$(cd domains/ontology && find . -name '*.llp' | sort)
theirs=$(cd "$NINA_NARRATIVES/ontology" && find . -name '*.llp' -not -path '*/sim/*' | sort)
[ "$mine" = "$theirs" ] || { echo "certify: domains/ontology's rule files are not nina-narratives' ontology/'s: copy it again" >&2; diff <(echo "$mine") <(echo "$theirs") >&2; exit 1; }
for unit in $mine; do
  cmp -s "domains/ontology/$unit" "$NINA_NARRATIVES/ontology/$unit" || { echo "certify: domains/ontology/$unit differs from nina-narratives' ontology/$unit: copy it again" >&2; exit 1; }
done
# The image ships (README 0.4.2) and this repository is public: its lock without this machine's paths
# (scripts/build_paths.py; nina-controller, 2026-12-13: the fix in the tool, not in care). Each build writes them, the
# SITL's runs below rebuild it too: made neutral whenever this ends, a failure's end included, and checked at the end.
runs=""
trap 'rm -rf "$runs"; python3 scripts/build_paths.py neutral domains >/dev/null 2>&1 || true' EXIT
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
arose = {(a['at'], a['what']): a for a in summary.get('arisings') or []}
for want in sc.get('arisings') or []:   # an occasion here: whether her rules say it now (an observed case: recorded only)
    a = arose.get((want['at'], want['what']))
    if a is None:
        bad.append('%s at %s: never told' % (want['what'], want['at']))
    elif want.get('observed'):
        print('%s: observed, %s at %s%s: %s (%s)' % (sc['scenario'], want['what'], want['at'], ' (quiet)' if a['quiet'] else '',
                                                   'said now' if a['said'] else 'not said', ', '.join(a.get('fired') or [])))
    elif bool(a['said']) != bool(want['said']):
        bad.append('%s at %s: %s, not %s (%s)' % (want['what'], want['at'], 'said' if a['said'] else 'not said',
                                                  'said' if want['said'] else 'not said', a.get('why') or a.get('fired')))
if bad:
    sys.exit('%s: %s' % (sc['scenario'], '; '.join(bad)))
if sc.get('cards'):
    print('%s: %d utterances reached their cards' % (sc['scenario'], len(sc['cards'])))
if sc.get('arisings'):
    print('%s: %d occasions as her rules say' % (sc['scenario'], sum(1 for w in sc['arisings'] if not w.get('observed'))))
EOF
done
python3 scripts/build_paths.py neutral domains   # the last build's lock: neutral, or certify fails
