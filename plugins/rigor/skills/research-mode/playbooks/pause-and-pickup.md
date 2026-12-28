# Pause and pickup

## Pause safely

Only on an explicit request to stop.

1. Finish the current atomic step or back out of it. Do not leave a half-written file.
2. Let running units finish or stop them by their own process id. Stop nothing you did not start.
3. Write a resume note: the goal, what is done, what is pending, the first action on resume, and the command that continues the run.
4. In the reply, separate what is on disk from what exists only in this conversation.

## Pick up earlier work

1. **Fix the scope and say it back**: which project, which period, which topic. Never quietly shrink "everything" to "the recent part".
2. **Read the handoff, the status board and the decision log** before the long history.
3. **Trust the disk over the notes.** Check what the notes claim against the files: counts, dates, whether a run finished.
4. **Build the picture**:
   - a capsule of at most five bullets;
   - one line per thread, tagged confirmed, running, failed its gate, or planned;
   - what was tried and did not hold. Null results are findings, and they stop the same idea being tried a third time;
   - recurring problems, including fixes that were later reverted.
5. **Look for gates that were defined and never run**, before opening anything new.
6. **Do not redo finished work, and do check inherited claims** against the original goal on the real artifact.
7. **Choose**: continue, confirm and close, overrule an earlier decision with a reason, or write up what went wrong.

**Reply**: the capsule, the tagged threads, and one next move.
