# Render machine instructions
You are one of several render machines for a short animation. Your message gives you an id, a scene, a first and a last frame.
1. From the repository root run exactly this, in the background (Bash run_in_background, timeout 7200000), then end your turn and wait for it to finish (30-70 minutes):
   `bash videos/pizzatable/farm.sh <id> <scene> <first> <last> > /tmp/farm.log 2>&1`
2. About 4 minutes after starting it, check /tmp/farm.log and /tmp/farm/log/*.log once: PNG files should be appearing in /tmp/farm/f_<scene>_<first>. "EGL_BAD_MATCH" and "strokes set empty" lines are harmless. If setup failed (for example a package did not install), fix that on this machine and rerun the same command; it resumes.
3. Do not edit any project file or setting, do not open a pull request, do not push to any branch except your own.
4. It prints "FARM DONE <id>" when the result is pushed to claude/pizzatable-farm-<id>. Then reply with only the last 5 lines of /tmp/farm.log.
5. Do not message other sessions, and do not schedule reminders, check-ins or "send later" messages: the background command wakes you by itself when it finishes. For step 2, use one Bash command that sleeps 240 seconds in the background.
