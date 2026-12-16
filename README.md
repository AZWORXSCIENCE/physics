![AZWORX SCIENCE — physics repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/physics/header.svg)

# AZWORX Science — physics

Perpustakaan fisika · Classical physics theory and safe virtual computation.

**Open Knowledge. Verifiable Science. Intelligent Research.**

Mission 05 — Physics MVP. Six bilingual engineering drafts, not released or scientifically certified. All concept records retain **L0 / NOASSERTION**.

## Learn and explore

| Concept | English theory | Indonesia | Derivation and evidence |
|---|---|---|---|
| SI Units | [Theory](concepts/si-units/theory.md) | [Catatan](concepts/si-units/learn.id.md) | [Derivation](concepts/si-units/derivation.md) · [Evidence](concepts/si-units/evidence.md) |
| Uniform Motion | [Theory](concepts/uniform-motion/theory.md) | [Catatan](concepts/uniform-motion/learn.id.md) | [Derivation](concepts/uniform-motion/derivation.md) · [Evidence](concepts/uniform-motion/evidence.md) |
| Acceleration | [Theory](concepts/constant-acceleration/theory.md) | [Catatan](concepts/constant-acceleration/learn.id.md) | [Derivation](concepts/constant-acceleration/derivation.md) · [Evidence](concepts/constant-acceleration/evidence.md) |
| Newton's Laws | [Theory](concepts/newtons-second-law/theory.md) | [Catatan](concepts/newtons-second-law/learn.id.md) | [Derivation](concepts/newtons-second-law/derivation.md) · [Evidence](concepts/newtons-second-law/evidence.md) |
| Conservation of Energy | [Theory](concepts/energy-conservation/theory.md) | [Catatan](concepts/energy-conservation/learn.id.md) | [Derivation](concepts/energy-conservation/derivation.md) · [Evidence](concepts/energy-conservation/evidence.md) |
| Pendulum Oscillation | [Theory](concepts/simple-pendulum/theory.md) | [Catatan](concepts/simple-pendulum/learn.id.md) | [Derivation](concepts/simple-pendulum/derivation.md) · [Evidence](concepts/simple-pendulum/evidence.md) |

Each package includes concept metadata, examples, test cases, citations and evidence. See [pinned mathematics prerequisites](CONCEPT_DEPENDENCIES.json).

## Reproduce

Python 3.12 recommended. Examples and tests require only the standard library. For Core structural checks, install the reviewed Core dependency set.

    python -m unittest discover -s tests -v
    git clone https://github.com/AZWORXSCIENCE/core.git ../azworx-core
    git -C ../azworx-core checkout --detach 46b19bfead19ddebf3462302915ae448273e2425
    python -m venv .venv
    .venv/bin/python -m pip install -r ../azworx-core/requirements.txt
    .venv/bin/python ../azworx-core/validator.py concepts/*/concept.json
    git clone https://github.com/AZWORXSCIENCE/mathematics.git ../azworx-math
    git -C ../azworx-math checkout --detach 0307a587a34ceb0c84aeb8eee2a0c5c8a19605be
    python tests/check_external.py ../azworx-math

Windows users can use the environment's Scripts/python.exe and list the six concept paths explicitly. Examples are idealized, bounded educational computations, not safety-critical or physical experiment instructions. Extreme floating-point inputs may be outside the supported numerical range.

## Evidence and provenance

- [Engineering report](evidence/mission-05.md), [actual numerical results](evidence/results.json)
- [Source registry](SOURCE_REGISTRY.json), [master references](REFERENCES.bib), [AI disclosure](AI_DISCLOSURE.md), [licensing/provenance](LICENSE_AND_PROVENANCE.md)
- [Roadmap](ROADMAP.md), [contributing](CONTRIBUTING.md), [AGENTS](AGENTS.md), [canonical standard](https://github.com/AZWORXSCIENCE/science/blob/main/standards/SCIENTIFIC_STANDARD.md)

Mathematics remains separate and unchanged. Human claim verification, rights clearance, independent reproduction, release and merge are separate gates. No blanket license grant.
