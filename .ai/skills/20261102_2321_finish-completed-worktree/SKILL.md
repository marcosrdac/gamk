# Finish a completed GAMK worktree

## When to use

Use this skill when removing a completed GAMK feature worktree and its already-integrated branch. Run it from the clean base checkout, never from the worktree being removed.

## Preconditions

The target worktree is removable only when all of these are true:

- the current checkout is on `main`;
- the target is registered under `.git-worktrees/`;
- the target branch has been fast-forwarded or merged into `main`;
- the target Git status is clean, including untracked files;
- `.ai/work/` contains no Markdown task files directly in its root; these files represent active or paused work;
- legacy `.ai/work/doing/` contains no task files other than `.gitkeep`;
- the target is not the main worktree and is not detached.

The helper never uses `git worktree remove --force` and never uses `git branch -D`.

## Procedure

From the repository root, inspect the checks and planned removal without changing anything:

```bash
nix shell nixpkgs#python3 --command python3 \
  .ai/skills/20261102_2321_finish-completed-worktree/scripts/finish-worktree.py \
  .git-worktrees/<worktree-name>
```

If the dry run passes, remove the worktree and delete only its already-merged branch:

```bash
nix shell nixpkgs#python3 --command python3 \
  .ai/skills/20261102_2321_finish-completed-worktree/scripts/finish-worktree.py \
  .git-worktrees/<worktree-name> --apply
```

Use `--keep-branch` only when the merged branch is intentionally needed for a release, audit, or later reference. Afterward, verify `git worktree list` and `git branch --merged main`, then run `git worktree prune` to clear stale administrative records.

## If cleanup is refused

Do not add a force flag. Read the reported condition and resolve it explicitly:

- active task: finish or pause the task, preserving its `.ai/work/` state;
- dirty files: inspect, commit, move, or intentionally preserve them;
- unmerged branch: integrate it into `main` or abandon it with a recorded reason;
- detached branch: recover the commit and name/record the branch before cleanup.

The worktree lifecycle is:

```text
create → implement → verify → close task → integrate into main → dry-run cleanup → apply
```

The helper also checks legacy `.ai/work/doing/` folders created before schema 6 moved active tasks to the `.ai/work/` root. The helper and its tests live in this skill's `scripts/` and `tests/` subdirectories.
