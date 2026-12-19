# AI Job Interview Simulator

A five-minute practice interview for an entry-level business role. The interviewer asks three questions, moving from a concept to an application and then to a decision involving risk. Feedback comes after the last answer.

## Run the project locally

Open the repository folder in a local chat client that reads `AGENTS.md` and project skills, such as Codex. The client supplies the language model. Start a fresh chat in the project folder and type **Start an interview**. Answer one question at a time, allowing about 60–75 seconds per answer. Ask for the full transcript after feedback if you want to save the conversation.

The included transcript excerpts and notes work immediately. The chat client may require a network connection. For longer source passages, prepare the full English captions once from the project root using Python 3.10 or later and an internet connection.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python transcripts.py --prepare
python3 transcripts.py --check
```

On Windows use `py` for `python3` and `.venv\Scripts\python.exe` for `.venv/bin/python`. A successful check reports 25/25 tracks. Rerunning preparation retries missing tracks. Once cached, passage lookup uses the Python standard library and runs offline. If YouTube blocks downloads, the bundled excerpts remain available.

## How the interviewer uses the sources

- [Project instructions](AGENTS.md) start the [interview skill](.agents/skills/ai-interview/SKILL.md).
- [Knowledge base](knowledge.md) connects each assigned video to timestamped passages, a short explanation and an original business exercise.
- [Anthropic Academy study notes](sources/anthropic-course-notes.md) cover the six modules of *AI Capabilities and Limitations*.
- [Caption reader](transcripts.py) retrieves English tracks from the original videos and stores them locally in `.transcripts/`. The repository includes short verified caption excerpts, original study notes and source links. Full caption files stay on the local device.

For example, `python3 transcripts.py --read V10 --at 329 --seconds 35` retrieves IBM’s discussion of how poor retrieval can leave a question unanswered. The interviewer uses selected passages as evidence during the interview. If a track becomes unavailable, the timestamped notes support a fallback session.

## Website version

[Open the two-question interview](https://ai-interview-practice-619.jonasnekzad.chatgpt.site). Enter a valid Gemini API key to receive feedback. The local project uses the chat client's own model and does not require the website key.
