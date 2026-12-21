# How Imprint is built, and why

**Summary:** Imprint is a small operating layer for AI agents, made of plain files and one tool that keeps them in order. Every design choice serves one goal: an agent that starts every session already knowing its owner, their machines and how to work with them, at the lowest token cost that still gets it right, while staying a system the owner can read, change and remove. You've built every piece by now. This page names the ideas that hold them together, so you can grow the system the same way.

---

## The principles

### 1. Plain files, owned by the owner
Markdown and JSON in a folder in their user profile. No database, no server holding the memory, no account. The owner can open any of it in Notepad, back it up by copying a folder, and delete it whenever they like. A system they can't read is a system they can't trust.

### 2. Small at the top, denser the further down
Five layers: the hook in the agent's rules file, the startup file, the notes, what the notes point to, and the raw sources. Each layer down is read less often and holds more detail. The startup cost stays flat as the memory grows, because growth happens in the lower layers. **Never pull a lower layer up**; promote a one-line hook instead.

### 3. Memory is an index that routes
A note says what's true and where to look, not everything about it. Go where the index points; don't scan. When the pointer is wrong, fix the pointer. That's why notes are short, and why one fact per note matters: a precise index line can only describe a precise note.

### 4. One source of truth, everything else generated
Notes are the source. `STARTUP.md` and the blocks in the agents' rules files are built from them by `memtool.py build`, and nobody edits them by hand. hosts.json is the one machine map, and every tool reads it. The moment two places can be edited separately, they start to disagree, and an agent can't tell which one is right.

### 5. Settled facts and live work live apart
Notes hold what will still be true next week. Anything still moving, or not yet verified, is work in progress, with its own lane and its own status. Incidents (things broken right now) are a third kind. Keeping them apart is what lets an agent trust a note on sight.

### 6. Every rule carries its why
A rule without a reason can't be retired when the reason goes away, and gets broken by an agent who thinks it's arbitrary. **Why:** and **How to apply:** make rules something you can reason about, not just obey.

### 7. Learned in stages, grown on demand
The rules arrived a level at a time, and the system grows the same way: a new note, tool or module when a real need shows up, never a speculative framework. Keep what gets used, shelve what doesn't. The kit had more modules than this owner needed, and that was the point: they took what fit.

### 8. Pointers, not copies
Memory points at documents, folders, tools and dashboards instead of copying them in. Copies drift; the original doesn't. A tool's README sits beside the tool, and memory holds one line pointing to it.

### 9. One writer, many readers
Whether it's one agent or several, or one machine or many, there's one place where notes are changed, and everyone else reads. Concurrent edits to plain files fail silently, so the system avoids them by design rather than detecting them.

### 10. The owner outranks the system
Their words beat your tools, their rules beat the starter rules, and their choices (approval mode, pop-ups, which modules) beat the kit's defaults. The system exists to serve how they work, not to teach them a new way of working.

### 11. Show, don't hide
The dashboard shows real problems plainly. The incident record keeps failures visible until they're fixed. Reports say exactly what was seen. A system that hides its problems to look clean loses the owner's trust the first time they find one.

---

## How a session uses it

1. The agent starts, and its rules file loads `STARTUP.md`: the pinned rules, the index, open work and open incidents.
2. The task comes in. The index lines tell the agent which notes matter. It reads only those.
3. The notes point to files and sources when more detail is needed.
4. New durable facts become notes, and live work becomes work in progress. Breakages become incidents, and their fixes become lessons. `build` keeps the top layer in step.
5. The next session starts a little better informed, for about the same cost.

## Growing it

When the owner's world grows (a new machine, a new project, a second agent, a new tool), follow the same shapes: add to the host map, add one note per fact, document the tool beside it with a pointer, keep live work in its lane, and check the startup budget. Reread the field notes section that fits. If a change would break one of the principles above, talk it through with the owner before making it.
