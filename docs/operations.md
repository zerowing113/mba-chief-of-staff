# Installation, updates and recovery

## Platform choices

Use an assistant with folder access. Codex and Claude Code can use their respective project entry points when supported. Claude Cowork can read the same playbook through folder access. Explicitly ask it to read AGENTS.md in a new session if necessary. Say “Show my MBA menu” if a slash command is unavailable. A chat with no writable folder can explain the setup but cannot persist it.

The local Python path uses standard-library file operations on Windows and macOS. When a host cannot run local scripts or lacks Python 3.9+, use the file procedure. Native sign-in, web navigation and scheduled runs depend on tools supplied by the host. Only enable what the student can verify. No host extensions or global configuration changes are required.

## File-only setup

The assistant should do these steps using folder tools. Use only a new empty private destination outside any code checkout. If the app cannot read both folders, ask for access to the extracted source as well as the destination. Never overwrite an existing project.

1. Copy the contents of starter into the private root, including all subfolders. Copy kit to a subfolder named Assistant. Copy VERSION into Assistant.
2. Copy kit/PLAYBOOK.md to both AGENTS.md and CLAUDE.md at the private root. Copy kit/START-HERE.md to START-HERE.md there.
3. Copy kit/skills/mba/SKILL.md to both .agents/skills/mba/SKILL.md and .claude/skills/mba/SKILL.md there if hidden directories are supported. Otherwise use the plain-language menu.
4. Write a root .gitignore containing a single asterisk wherever supported. Add FILE-ONLY.md with the source repository, exact release version and installation date. Verify the two playbooks, all five module skills, Memory/Current.md and the blank profile. Return to SETUP.md step 2. File-only mode can use the brief template and checkbox notes without running code.

## Update a workspace

Follow kit/skills/mba-update/SKILL.md. Always work from a separate clean copy. Compare the previous release to the new one, including any changed permissions, before allowing the new source to run. Keep a private backup. For a Python installation the command below previews changes if the manifest exists. Apply only after checking the preview.

```text
python3 install.py "/path/to/existing workspace"
python3 install.py "/path/to/existing workspace" --apply
```

The installer fingerprints shared files. It leaves the starter tree alone on updates and reports retired files for review. Move intentional edits to My-Skills, then restore only the known original shared files before retrying. Keep student records out of the source directory. A newly introduced starter template can be added separately when useful.

For a file-only install compare each managed file with its exact prior version. Copy only unchanged shared files and new files with no existing destination. If a baseline cannot be found, present differences for review. Preserve student edits, privately stored data and unrecognized files. Refresh the two root instruction files and menu shortcuts only when unchanged locally. Update FILE-ONLY.md after verification. Do not replace the entire workspace.

## Recovery and development

If an update is interrupted, compare the workspace to the previous backup and restore only affected managed files plus their matching manifest. Keep personal data intact. For a fresh install interrupted before the manifest was written, use another empty folder and reconcile notes if needed. Never delete the old folder automatically.

Maintainers can run `python -m unittest discover -s tests -v` from the source. The tests use only temporary folders and fictional details. To verify a release, repeat from a fresh clone, check local Markdown links and review exactly what is tracked. Do not include credentials, academic materials or personal records in issues or pull requests.
