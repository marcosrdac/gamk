# PowerShell wrapper validation on NixOS

## When to use

Use this skill when changing or reviewing `scripts/install.ps1`, `scripts/copy-install.ps1`, their argument forwarding, or their documented exit behavior. It is also relevant when collecting Linux-side evidence for the separate Windows validation task.

## Procedure

Run the validation script from the repository root:

```bash
nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py
```

The runner obtains `nixpkgs#powershell` and `nixpkgs#python3` temporarily when `pwsh` or Python are not already available. It uses temporary directories and does not modify the repository or a user project.

Confirm that the probe covers:

- parsing both `.ps1` wrappers;
- `install.ps1 plan` with a target path containing spaces and no writes;
- full `install.ps1` argument forwarding and Linux symlink creation;
- read-only `install.ps1 status` after a successful install;
- blocked full installation with no partial writes;
- clean and blocked `copy-install.ps1` behavior;
- read-only `plan-mother` forwarding.

If a wrapper or exit-code behavior changes, update the runner and this skill in the same task, then rerun the complete Linux probe. Record the exact result and keep native Windows validation open until it runs on Windows or a Windows CI runner.

## Evidence boundary

A passing NixOS probe demonstrates PowerShell Core parsing and wrapper behavior on a Linux filesystem. It does not demonstrate Windows `os.name == "nt"` behavior, NTFS symlinks or junctions, `cmd.exe mklink /J`, Windows permissions, or Windows path semantics. Never describe this probe alone as Windows support.

## Maintenance

Keep this skill, its runner, and the Windows validation task synchronized when wrapper commands, exit codes, or coverage change. Keep skill-specific scripts and supporting material inside this skill directory.
