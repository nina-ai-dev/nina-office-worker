#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${METISC:?set the pinned compiler}" "${NINA_NARRATIVES:?set the SITL checkout}"
report=$(cd domains && METIS_HOME="$PWD" "$METISC" build .)
grep -Fx "image office v-$(cat domains/image.golden)" <<<"$report"
fixtures=(scenarios/cognition/office-*.yaml)
test "${#fixtures[@]}" -eq 12
for fixture in "${fixtures[@]}"; do
  "$NINA_NARRATIVES/sitl/run.sh" "$PWD/$fixture"
done
