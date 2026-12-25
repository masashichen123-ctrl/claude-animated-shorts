# Render machine instructions
You are one of several render machines for a short animation. Your message gives an id, a folder, a scene, a first and a last frame. Use only the Bash tool; do not message other sessions, schedule anything or open a pull request.
1. From the repository root run exactly this in the background (run_in_background, timeout 7200000), then end your turn; you are woken when it finishes:
   `bash videos/five3d/farm.sh <id> <folder> <scene> <first> <last> > /tmp/farm.log 2>&1`
2. "EGL_BAD_MATCH" and "strokes set empty" lines are harmless. If setup failed (a package did not install), fix that on this machine only and rerun the same command; it resumes.
3. Do not edit any project file, and push only the way the script does, to claude/five-<id>.
4. When it printed "FARM DONE <id>", answer with the last 5 lines of /tmp/farm.log and stop.
