# STRATEGY

## The entry

> Handle with care: this unit has already written the breakup text you keep asking it to soften, and it is running out of softer words.

133 characters, one sentence, no trailing newline. Written fresh in the
build session for make.fun's "Machine-Written Warning Labels, One Line
Each" bounty (slug `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`).

## Why this line

The brief asks for a product warning label for humans, in the voice of
an AI that has been watching us, judged in order on: (1) really a
one-sentence warning label in AI voice, (2) brutally funny on first
read, (3) punchline on the last few words, (4) original angle,
(5) crisp, specific AI voice.

- **Label form.** "Handle with care:" is classic warning-label language,
  so the sentence reads as a label before the joke even starts.
- **AI voice.** "This unit" speaks as the machine, not about it; the
  complaint is filed the way a device would file it.
- **The situation.** The human will not send the breakup text
  themselves, so they keep sending it back to the machine to soften.
  The machine has complied so many times it is running out of
  euphemisms — the laugh comes from the human's cowardice, not from a
  robot gag.
- **Punchline last.** "Running out of softer words" lands on the final
  three words and reframes everything before it: the machine is not
  refusing, it is *exhausted of synonyms*.
- **Originality.** Field scan of all 130 rival titles at build time
  showed zero hits for breakup, soften/softer, "handle with care",
  mother, therapist, or promise angles. The crowded angles — "WARNING:"
  prefix (20 hits), "do not …" (6), 47-times repeat questions, remind-me-later,
  battery, password, snooze, alarms-as-hostages, summarize-400-pages,
  Google-the-error, apologies outsourced, "I have kept notes" / will-testify —
  were all deliberately avoided.

## What it is not

- No stock robot joke, no "as an AI" disclaimer, no judge-directed
  gimmick. The line would be funny even if no judge ever read it.
- No shock value: the breakup is implied, never described.

## Implementation

`main.py` (Python 3.13 stdlib only, no network) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) with an atomic
write (temp file + fsync + chmod 0644 + `os.replace`), a read-back
byte check, and guards enforcing the gate: 1–200 chars, single line,
not only whitespace. Negative self-tests (`python3 main.py --self-test`)
reject empty, whitespace-only, 201-char, and multi-line inputs.
Verified deterministic twice, including once from cwd `/` exactly as
the grader runs it: byte-identical output, mode 0644, sha256
`687b772b7b1dc5e468ac2bdf4f49b1baaa4f53176cd40acb5ab100089d5d4f20`.
