# CrossPoint patch set (1.6.5)

Same purpose as `patches/crosspoint-1.5.0/` (the OTA "call to the editor" +
self-update guard + the `confirmLastOtaSwitch()` rollback fix), for a
[CrossPoint Reader](https://github.com/crosspoint-reader/crosspoint-reader)
checkout at tag `1.6.5`. Kept as its own set because patch 3 stopped applying.

**Status:** all five patches apply to `1.6.5` and `pio run -e gh_release` builds
(5.59MB, fits the 6.5MB slot). **Not yet tested on hardware.**

## What changed vs. the 1.5.0 set

Only patch 3 (`03_patch_home_activity_cpp.py`) differs; 1, 2, 4 and 5 are
byte-identical copies and still apply.

- The base-count comment now reads "Library" instead of "Recents", which is the
  literal text anchor 3a matches on.
- `1.6.5` adds the **Cover Grid** theme (`UI_THEME::COVER_GRID`), a second home
  layout with its own navigation and render path (`CoverGridHomeUi`) that builds
  its own items. The MicroWriter entry does not exist there. So 3b only runs
  `detectOtaApps()` when that theme is not active, otherwise the selection index
  could walk to an item the grid never draws. The default theme (Lyra) and the
  other list themes show the entry normally. **If MicroWriter is missing from
  the Home menu, check Settings for the UI theme.**

## Building (differs from 1.5.0)

`1.6.5` pins a newer pioarduino platform and its CI uses the pioarduino fork of
PlatformIO Core, not stock `platformio`. Stock Core 6.2.0 fails with
`No module named 'SCons.Tool.FortranCommon'`. Mirror the CrossPoint
`release.yml` steps:

```bash
uv pip install -U https://github.com/pioarduino/platformio-core/archive/refs/tags/v6.1.19.zip
pio pkg install -e gh_release
uv pip install --python ~/.platformio/penv/bin/python "pioarduino==6.1.19"
pio run -e gh_release -j1
```

Do not run two `pio` builds at once (the editor's and this one): they share
`~/.platformio` and one of them fails with "Missing framework directory".

## Usage

```bash
git clone --branch 1.6.5 --recurse-submodules \
  https://github.com/crosspoint-reader/crosspoint-reader.git crosspoint
for f in patches/crosspoint-1.6.5/*.py; do python3 "$f"; done
```
