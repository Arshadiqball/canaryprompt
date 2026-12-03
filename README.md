# canaryprompt

A prompt file is kept only when every canary still matches.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `policybench` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_canaryprompt.py
```
