# Platform support and validation

Linux installer behavior is covered by `scripts/test_install.py`. Bash parsing and wrapper invocation have been tested.

PowerShell Core can be probed on NixOS with the runner in the [PowerShell wrapper validation skill](../skills/20261102_2239_powershell-wrapper-validation/SKILL.md). That probe covers parsing, argument forwarding, no-write blocking, and Linux-side wrapper behavior.

Native Windows behavior remains unverified. NixOS PowerShell results do not establish NTFS symlink permissions, `cmd.exe` junction fallback, native Windows path semantics, or native PowerShell filesystem behavior. Validate those on a Windows host or Windows CI runner before describing Windows support as verified.

The current boundary is summarized in the [README](../../README.md#windows-and-nixos-boundaries). Keep platform claims tied to the environment and behavior actually validated.

## Open validation and distribution work

- [Native Windows installer validation](../work/pool/backlog/20261102_2246_validate-native-windows-installers.md) — required evidence before claiming native Windows support.
- [Git submodule distribution study](../work/next/010_20261102_2005_study-submodule-global-source.md) — evaluate an alternative way to share the global context source.
