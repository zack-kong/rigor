# Research code change

For a refactor, a new option, a port, or a cleanup in code that already produced results.

1. **Pin current behaviour first.** Run a fixed-seed case and store its outputs as the reference. A linter pass is not a pin. Never edit the reference to make a comparison pass.
2. **Name the data shape before the logic**: what goes in, what comes out, units, array shapes, which file owns each constant.
3. **Subtract before adding.** Remove dead paths and duplicate copies of a constant before building on them.
4. **New behaviour is opt-in and default-off**, so every earlier result still reproduces.
5. **Change in small steps**, comparing against the reference after each. Compare outputs by loading them, array by array, and say whether the match is exact or within a stated tolerance. Compare arrays that may hold NaN as bits.
6. **A port reproduces the original exactly, bugs included**, before any improvement. Fix the bugs afterwards as separate, visible changes.
7. **Validate at the boundary**: check units, ranges and split names once where data enters, then trust them inside.
8. **State constraints as asserts or tests, not comments.** A constraint comment may be removed only after its check exists and has been seen to fail. Keep the source of a number in a parameter register with a test that the code matches it.
9. **Bugs found on the way are split out**: reported, fixed in their own change, with the list of earlier results they may have affected.
10. **Run the project's linter** on the files you changed and fix what your change introduced. List what was already there.

**Reply**: what changed, the comparison against the reference (exact, or the largest difference and where), that defaults are unchanged, bugs found and which results they touch.
