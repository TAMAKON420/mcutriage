# Third-party dependencies and assets

Project code and the locally authored logo source are provided under MIT.
Dependencies and platform UI retain their own licenses and rights. The source
archive does not vendor their implementations or bundle a Python/Tk runtime.

| Component | Use | License information |
| --- | --- | --- |
| [pySerial](https://github.com/pyserial/pyserial) | Runtime serial enumeration, installed by pip | Installed 3.5 metadata: BSD; retain upstream notices if redistributing it |
| [Python](https://www.python.org/psf/license/) / [Tkinter](https://docs.python.org/3/library/tkinter.html) | User-provided runtime and GUI | Their distributions carry their own terms; no runtime is bundled |
| [pytest](https://github.com/pytest-dev/pytest) | Development tests | Installed metadata: MIT |
| [setuptools](https://github.com/pypa/setuptools) / [build](https://github.com/pypa/build) | Packaging | Installed metadata: MIT |
| [Ruff](https://github.com/astral-sh/ruff) | Static checks | Installed metadata: MIT |
| [checkout](https://github.com/actions/checkout) / [setup-python](https://github.com/actions/setup-python) | CI references | Official pinned actions; not vendored into this source |

`assets/logo.svg` is a locally authored geometric microcontroller/status mark;
`assets/logo.png` is its local raster export. No external image-generation request,
stock icon, manufacturer mark or font file was used for it.

The screenshots show the actual running application with a synthetic error
example. They include ordinary platform UI; they do not confer rights over a
third party's platform design. No manufacturer schematic, firmware image, school
project screen or competitor implementation is included. Metadata was removed
without altering the screenshots' decoded pixels.

Comparative research links to public sources without copying their implementation.
Tests use synthetic identities/logs. If a later distribution bundles dependencies
or a runtime, include the notices required by those exact bundled versions.
This inventory is a source review, not legal certification or trademark clearance.
