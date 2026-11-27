# Clip Evidence Lab

A runnable example from Clip Evidence Studio, a bilingual video question-answering project. When an answer cites a video frame, two questions matter: does the reference resolve, and does the image support the claim?

## Run the experiment

Run `python3 demo.py` with Python 3.8 or later. It creates a tiny red image, builds a trusted frame catalog, and exercises the original contract validator. No API key, model download, or external media is needed.

| Input | Expected result |
| --- | --- |
| Listed frame ID and correct description | Reference resolves |
| Timestamp supplied in the ID field | Rejected |
| Invented frame ID | Rejected |
| Listed frame ID and unrelated description | Reference resolves; claim still needs review |

The application owns the mapping from ID to timestamp and image. The validator checks the response schema, looks up each ID in the trusted catalog, and hashes the referenced file. A valid hash establishes which bytes were cited.

In an earlier model experiment, four previously failing single-frame questions went from zero resolvable citations to four after the prompt supplied allowed IDs and timestamp mapping moved to application code. Those were four selected cases, and both inputs and instructions changed. The offline demo above illustrates the contract using synthetic data; it does not reproduce that model run.

This public edition shares the validator and a standalone demonstration from the larger research project. Developed iteratively with Codex.
