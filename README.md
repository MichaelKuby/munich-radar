# Munich Radar

A weekly digest of niche Munich events, shown in an iPhone Scriptable widget. The repo holds everything, so the AI provider that runs it can be swapped at any time.

| File | Role | Who edits it |
|---|---|---|
| `taste-profile.md` | What I like: artists, art, past favourites, hard no's | Me |
| `preferences.md` | Sources, venues, rules, output branch | Me |
| `task-prompt.md` | Provider-neutral instructions for the weekly run | Me, rarely |
| `munich-events.json` | Output the widget reads | The runner, weekly |
| `scripts/validate.py` | Schema check the runner runs before committing | Rarely |
| `scriptable/munich-events.js` | The full widget + detail view, loading from GitHub | Copied into Scriptable |
| `scriptable/set-token.js` | One-time Keychain setup for the read token | Run once, then delete |

**How it flows:** a scheduled agent (any provider) reads the `.md` files, researches, writes `munich-events.json`, validates it and pushes. The widget fetches that file from GitHub and caches the last good copy. No laptop is involved.

---

## Implementation plan

### 0. Decide which Claude account runs it (5 min)
The runner only needs web access and push access to this repo, so any account works. If it runs on the KI group work account, check first that personal use is OK there. Moving it later only means re-creating step 5 elsewhere.

### 1. Create the repo (10 min)
- On GitHub, create a **private** repo called `munich-radar`.
- Upload all files from this folder, keeping the structure.
- Never commit tokens. `.gitignore` covers the common cases.

### 2. Fill in the taste profile (20–30 min, the most important step)
- Edit `taste-profile.md`. A rough brain dump is fine, or have an AI turn one into the file for you.
- Look over `preferences.md` too: the venue list, the "mostly inside Munich" rule and the ignored sources are starting guesses.

### 3. Give the widget read access (10 min)
- GitHub → Settings → Developer settings → **Fine-grained token**.
  - Repository access: **only `munich-radar`**.
  - Permissions: **Contents: Read-only**. Nothing else.
  - Expiry: up to 1 year. Put a renewal reminder in your calendar.
- In Scriptable, create `set-token.js` from this repo, run it once, paste the token, then delete the script.
- If the token ever leaks, revoke it on GitHub and create a new one. It can only read this one repo.

### 4. Switch the widget to GitHub (5 min)
- In Scriptable, replace the whole contents of `munich-events.js` with `scriptable/munich-events.js` from this repo.
- Set `REPO` at the top to `your-user/munich-radar`.
- Open the script once in Scriptable. It should load from GitHub. With the empty seed file it shows "Nothing picked yet".
- The widget falls back to the last cached copy when offline, then to the old iCloud file during the transition. "offline" in the header means it's showing a cached copy.

### 5. Set up the scheduled run (15 min)
- In Claude, connect GitHub and grant access to **only** the `munich-radar` repo.
- Create a weekly scheduled task: Mondays at about 07:50 Europe/Berlin, attached to the repo, **not** tied to a computer.
- The task prompt is one line: `Follow task-prompt.md in the munich-radar repository.`
- **Check the push target.** Some runners may only push to their own branches (e.g. `claude/...`) rather than `main`. If so, set that branch name under "Output" in `preferences.md` and as `BRANCH` in the widget.

### 6. Test end to end (15 min)
- Trigger the task once by hand.
- Check that a commit called `events: <date>` appears, that only `munich-events.json` changed, and that it passes `python3 scripts/validate.py`.
- Refresh the widget on your phone and open the detail view.
- Read the digest and tune `taste-profile.md` if the picks feel off. Expect two or three weeks of tuning.

### 7. Clean up
- Delete the old disabled "Munich weekend events digest" task on the KI group account, once the new one has run successfully.
- The old `munich-events.json` in iCloud can stay as a fallback, or be deleted.

---

## Switching providers later
Give the new agent web access, push access to this repo and a weekly schedule, with the same one-line prompt. Nothing in the repo or the widget changes.

## Editing from the phone
- **GitHub mobile app or website:** fine for quick edits to the `.md` files.
- **Working Copy (iOS):** shows the repo as a folder in the Files app. Pushing is a paid feature.
