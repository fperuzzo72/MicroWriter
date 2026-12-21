# CrossPoint patch set (2.1.0)

Same purpose as `patches/crosspoint-1.6.5/`, for tag `2.1.0`. Patches 1, 2, 4
and 5 are byte-identical copies.

Patch 3 differs in one line. Every 1.6.5 text anchor still matches, so the old
set applies cleanly and is still wrong: 2.1.0 made the optional Home item either
Plugins or OPDS (`slotItem()`), and counting base items with `hasOpdsServers`
leaves the sibling-app entry visible but dead when only Plugins is enabled.

Build with the pioarduino Core, as described in `patches/crosspoint-1.6.5/README.md`.
The entry does not exist in the Cover Grid theme.
