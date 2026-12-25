# VoxType · dictation workflow prototype

[![Checks](https://github.com/abdallah-mo/voxtype/actions/workflows/ci.yml/badge.svg)](https://github.com/abdallah-mo/voxtype/actions/workflows/ci.yml)

Explore where human review belongs in an offline dictation app. This Python prototype simulates a hotkey, returns a fixed transcript and language, normalizes spacing and asks the caller for approval before simulated insertion.

```mermaid
flowchart LR
  A[capture.py] --> B[transcription.py]
  B --> C[correction_review.py]
  C --> D{Explicit approval?}
  D -->|True| E[insertion_settings.py]
  D -->|Otherwise| F[Stop]
```

## Try it

Use Python 3.11 and its standard library from the repository root. No model, microphone, keys or installation required.

```sh
python -m mvp_integration
python -m unittest discover -s tests -v
```

The demo returns `inserted: False` (Python dictionary). To review the actual string interactively:

```python
from mvp_integration import VoxTypeMVP


def confirm(text):
    print(text)
    return input("Approve? [y/N] ").strip().lower() == "y"


print(VoxTypeMVP().run_pipeline(approve=confirm))
```

Only `True` authorizes the current text. Settings live in memory. There is no OS integration, recognition model, persistent storage or measured transcription accuracy. The [design](docs/spec/voxtype-spec.md) and Markdown test scenarios describe intended behavior. The executable tests cover the current simulation.

For contributions, use synthetic inputs, preserve the default refusal to insert and add a regression test. Keep recordings and transcripts out of Git.
