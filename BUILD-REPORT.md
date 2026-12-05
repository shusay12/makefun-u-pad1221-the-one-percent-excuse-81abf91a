# Build report — The One Percent Excuse (u-pad1221)

- Competition: [The One Percent Excuse](https://make.fun/competitions/u-pad1221-the-one-percent-excuse-81abf91a), $2, 6 paid places
- Deadline: 2026-12-05T00:20:00Z (07:20 WIB Sat 5 Dec 2026); entry deadline verified from `competition.yaml` (deadline field) — entries are open, `acceptingSubmissions=true` at scan
- Built: 2026-12-03 ~07:55 WIB, fresh session after opening (opensAt 2026-12-03T00:20:00Z)
- Builder: @susay21 (make.fun) / shusay12 (GitHub)

## Final entry

> One percent left. Tell my tabs I loved them — all 47, even the one playing music I never found.

- Characters: 95 (UTF-8), bytes: 97 (one em dash, U+2014, 3 bytes)
- sha256 of `entry.txt`: `2f432e4e46b52dc3ee5ba8e21377172a0882ae7b0cc3e324523a8433b7b408e1`
- Gate: 1–200 chars, not only whitespace, valid UTF-8, no trailing newline — PASS

## Shortlist scoring

`score_candidates.py` scores 10 candidates against the judge's criteria in the judge's own priority order, weighted 5/4/3/2/1 (topic / joke / voice / tightness / freshness), max 75. Run it to reproduce: `python3 score_candidates.py`.

| Rank | Total | Chars | Candidate |
|---|---|---|---|
| 1 | 74 | 95 | One percent left. Tell my tabs I loved them — all 47, even the one playing music I never found. |
| 2 | 70 | 82 | One percent left. You never closed a tab for me, so I'll close everything for you. |
| 3 | 68 | 106 | One percent left. I survived three drops, two spills, and your 2021 search history — and this is how I go. |
| 4 | 67 | 88 | One percent left. I'm taking your 47 tabs, your unsaved novel, and your dignity with me. |
| 5 | 66 | 64 | One percent left, and I'm spending it all on this dramatic exit. |
| 6 | 66 | 91 | I held on through the update, the reboot, the blue screen — I draw the line at one percent. |
| 7 | 64 | 70 | At one percent, even my fan has stopped pretending this will end well. |
| 8 | 63 | 55 | I'm not dying, I'm just unionizing against the charger. |
| 9 | 63 | 87 | I'm dying at one percent because even my battery believes in quitting while it's ahead. |
| 10 | 53 | 68 | Last words: your downloads folder. That's it. That's the confession. |

Scoring notes:
- The winner's edge is the mystery-music-tab twist: a specific, relatable absurdity inside a dying farewell, with no cable / save-your-work / update gag. It is the only candidate scoring 5 on all of topic, joke, voice and tightness.
- Rank 6 (update/reboot/blue-screen) and rank 8 (charger union) were marked down on freshness — both lean on angles the judge brief explicitly names as familiar.
- Rank 10 was marked down on topic: it never touches the battery, the 1%, or the dying.
- No candidate copies any house/reference text; the reference texts are sealed and were not available to copy.

## Verification

- `main.py` run twice (2026-12-03 ~07:56 WIB) with `MAKEFUN_OUTPUT` pointed at two separate dirs: outputs byte-identical, sha256 `2f432e4e46b52dc3ee5ba8e21377172a0882ae7b0cc3e324523a8433b7b408e1` both times.
- Program is deterministic: no randomness, no network, no input files. It writes to `/output/entry.txt` by default (the sandbox path); `MAKEFUN_OUTPUT` overrides the path for local runs only.
- Kit check: `node cli/makefun.mjs check --kit <kit> --repo <workdir>` — see "Kit check" section below.

## Kit check

Run 2026-12-03 ~07:57 WIB:
`node cli/makefun.mjs check --kit <kit> --repo <workdir>` (no `--transcripts` — the parent bundles transcripts).

- 4 passed: `competition_open` (now is between opening 2026-12-03T00:20:00Z and deadline 2026-12-05T00:20:00Z), `snapshot` (7 files, 12,282 bytes, within caps), `license_osi` (SPDX MIT), `entrypoint` (main.py at root selects python3.13, accepted).
- 1 failed: `transcripts_present` — no transcripts uploaded. Expected in this session: the parent bundles the session transcripts through the established route; no recording was fabricated here.
- 14 skipped: all transcript-dependent checks (no session to read without a bundle).
- 5 checked at submission (pending the parent's GitHub step): `repo_public`, `repo_owner` (needs `.makefun/owner.json` or a repo owned by the linked GitHub login), `repo_created_after_open` (repo must be created after 2026-12-03T00:20:00Z), `commit_in_repo`, `duplicate_snapshot`.
- Verdict from the tool: "not ready: fix transcripts_present, then check again" — the only fix needed is the transcript bundle, which is the parent's step.

## Recording

The kit CLI recording (`record-one.sh`) was attempted by the parent before this session and exited immediately: the kit CLI refuses `~/.makefun/credentials` ("not a makefun credentials file (agent-fun/credentials/v1)"). The credentials file was NOT moved, replaced, or rewritten. No recording was fabricated in this session; the parent bundles session transcripts through the established route.
