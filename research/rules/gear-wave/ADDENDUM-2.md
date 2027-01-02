# Addendum 2 to RULE.md: the first list and what is measured of it

Written on 31 December 2026, before any archive on the list was opened. `RULE.md`, `ADDENDUM-1.md` and all scripts stay as sealed. Nothing here changes how a telescope is judged; 1 narrows what is measured of each.

The list: `refs/seestar/new-telescopes-2026-12-31/list.md`, sha256 `ba1d2e7fad735af3077ba5126ef3ebc127b140d2037c77d787c5fcbc9f574c34`; 9 S50, 7 of the S30 family, 1 S50 Pro, 1 of unnamed model. The operator's own list with the archive names has sha256 `5ad55bf9657da6c917fefce48429441e6a5515c26cdcf97ac56133ac0bfc4cf4`.

1. **One archive for each telescope** in place of all its sessions or five of them (`RULE.md` 1.2): the one with the most hours by its name, as the operator's list has it; for T8 and P5 both. Every session in it that meets `RULE.md` 2 is measured and counts.
2. **No second try.** Once a telescope has a session that counts, no further archive of it is opened for this verdict, whatever the result. Only when an archive has no session that counts (not EQ by the header, too short, unreadable) is the telescope's next one by hours opened, until one counts or none is left. That is decided from the script's list of what it left out and from the frame counts, never from a period.
3. **C4 and T12** were in the first round, where the script found no usable frame; no period was seen. They are measured like the others, and the script's reason is written down this time. Without EQ mode in the header they are named and do not count. A header that says nothing about EQ mode counts as "not EQ".
4. **C10:** frames of 10 s and of 20 s are separate sessions, each with its own cuts; together they give the one period of C10.
5. **C6, C7 and T11** were filtered by their owners. The gaps count as pauses, and the telescopes count like the others. The result is told a second time without these three; that decides nothing.
6. **X1** gets the next free code of the model its header names: C13, T13 or P6. A model other than these is named and not counted.
7. **The same telescope twice** (`RULE.md` 1.3): when two codes turn out to be one telescope, the sessions of both go under the lower code. When it is an old one, it leaves the count of new ones and is named.
8. **Left out by name:** archives of mosaics and one set in alt-az mode. Telescopes that have nothing else on the drive are named with the result by number and reason.
