# SOVEREIGN Premium Web Design Suite

A local catalog of six plugins for web design, motion and UI review. Five independent projects provide the design resources. A Python router reads a Portuguese or English brief and selects the relevant modules.

Download and extract the repository, then open [demo/Mare.html](../demo/Mare.html) locally. Select **Ouvir** to start Web Audio. Use the arrow keys to change scenes. The demo works offline. Its editable source is in [demo/site](../demo/site/).

From the repository root, use Python 3.10 or newer to compare two briefs.

```bash
python3 scripts/suite.py demo/BRIEF.md
python3 scripts/suite.py demo/DASHBOARD.md
python3 -B -m unittest discover -s tests -v
```

The default command only selects modules. An agent uses the packaged skills to implement the interface. Optional execution requires trusted inputs and the dependencies for the selected checks. See [installation commands](INSTALACAO.md), [testing notes](QUALIDADE.md) and [upstream credits](../THIRD_PARTY.md). This is an independent distribution. Installing a local marketplace does not enroll a ChatGPT account or publish anything.
