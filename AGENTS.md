# Reviewing AP CSP FRQ Mastery responses

When the user asks for a quality review of model output, follow “Review an AI response” in [SKILL.md](SKILL.md). Check the actual [Phrase Bank](references/phrase-bank.md) even when the user only asks for an overall evaluation. Compare the wording in both templates and answers. Propose specific Avoid / Prefer pairs for gaps, distinguish missed existing advice, and say when no change is needed. Group recurring issues across a batch. Keep private examples and model transcripts out of the repository.

A review alone does not authorize edits. For an approved change, use anonymous practice examples, update the source and version, rebuild with `python3 tools/build_release.py` and run `python3 -m unittest discover -s tests`. Check both student downloads before release.
