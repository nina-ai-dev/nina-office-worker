#!/usr/bin/env bash
# certify.sh: the Office Worker's certification: its image built and compared with image.golden, then Volume II's
# twelve chapter fixtures through nina-narratives' SITL (NINA_NARRATIVES: its checkout; METISC: the pinned compiler).
set -euo pipefail
cd "$(dirname "$0")"
: "${METISC:?set the pinned compiler}" "${NINA_NARRATIVES:?set the SITL checkout}"
step="$NINA_NARRATIVES/sitl/semworld-step"
[ -x "$step/semworld-step" ] || (cd "$step" && go build -o semworld-step .)   # the world fold the SITL runs
report=$(cd domains && METIS_HOME="$PWD" "$METISC" build .)
grep -Fx "image office v-$(cat domains/image.golden)" <<<"$report"
fixtures=(scenarios/cognition/office-*.yaml)
test "${#fixtures[@]}" -eq 12
for fixture in "${fixtures[@]}"; do
  "$NINA_NARRATIVES/sitl/run.sh" "$PWD/$fixture"
done
