# CS2 Razer Macro - Counter-Strike 2 recoil macros (all full-auto guns)

This pack has a Razer Synapse macro for every full-auto gun in CS2 that has a fixed spray pattern. A macro holds the left mouse button for one full magazine and pulls the mouse along the gun's spray pattern, so the bullets stay on target.

The patterns come from the CS2 game files: per-bullet stick points in degrees, built with the open-source model from [akiver/cs-spray-patterns](https://github.com/akiver/cs-spray-patterns) (MIT license, checked against CS2 demos). CS2 uses a fixed pattern per weapon, so the same file works every spray.

## Guns in this pack

| Gun | Type | ms per shot | Shots | Total climb |
| --- | --- | --- | --- | --- |
| AK-47 | Assault rifle | 100 | 30 | 10.3 deg |
| M4A4 | Assault rifle | 90 | 30 | 9.3 deg |
| M4A1-S | Assault rifle (silenced) | 100 | 20 | 6.0 deg |
| Galil AR | Assault rifle | 90 | 35 | 6.5 deg |
| FAMAS | Assault rifle | 90 | 25 | 6.4 deg |
| AUG | Assault rifle | 100 | 30 | 8.1 deg |
| SG 553 | Assault rifle | 110 | 30 | 8.5 deg |
| MAC-10 | Submachine gun | 75 | 30 | 7.5 deg |
| MP9 | Submachine gun | 70 | 30 | 10.8 deg |
| MP7 | Submachine gun | 80 | 30 | 5.6 deg |
| MP5-SD | Submachine gun | 80 | 30 | 5.6 deg |
| UMP-45 | Submachine gun | 90 | 25 | 8.9 deg |
| P90 | Submachine gun | 70 | 50 | 7.2 deg |
| PP-Bizon | Submachine gun | 80 | 64 | 7.0 deg |
| M249 | Machine gun | 80 | 100 | 12.3 deg |
| Negev | Machine gun | 75 | 150 | 9.9 deg |
| CZ75-Auto | Pistol (full auto) | 100 | 12 | 10.1 deg |

Not in this pack: the semi-auto guns (pistols, shotguns, G3SG1, SCAR-20, AWP, SSG 08, R8 Revolver). They fire one shot per click, so a "hold the button" spray macro does not fit them.

## Files

| Path | Use |
| --- | --- |
| `Synapse4/` | Razer Synapse 4 macros: `CS2_<Gun>_NoRecoil_Synapse4.xml` |
| `Synapse3/` | Razer Synapse 3 macros: same names, `_Synapse3.xml` |
| `make_cs2_macro.py` | Script that builds the XML files for your own sensitivity |
| `cs2_patterns.json` | Spray pattern data used by the script |

The prebuilt files are tuned for **in-game sensitivity 1.0** (about 52 cm per 360 turn at 800 DPI). If your sensitivity is different, make your own files (see Tune).

## Install (Razer Synapse 4)

1. Open Razer Synapse 4 and go to the **Macro** tab.
2. Click **...** next to the macro list and pick **Import**.
3. Pick the file for your gun, for example `Synapse4/CS2_AK47_NoRecoil_Synapse4.xml`.
4. Open your mouse, then **Customize**. Pick a side button (Mouse Button 4 or 5).
5. Choose **Macro**, select the macro (for example **CS2 AK-47 NoRecoil**), set playback to **Play once**, then click **Save**.
6. In game, press the side button to fire one full spray.

You can import several macros and move the one you need to the side button before a match.

Synapse 3: use the import icon at the top of the macro list with a file from `Synapse3/`, then assign the macro to a side button the same way. Synapse 3 and Synapse 4 files are not interchangeable.

## Tune it for your sensitivity

Your in-game sensitivity changes how far the mouse must move for the same spray. Rebuild the file with your sensitivity:

```
python3 make_cs2_macro.py --weapon ak47 --sens 1.5 --out my_ak47.xml
python3 make_cs2_macro.py --weapon ak47 --version 3 --sens 1.5 --out my_ak47_syn3.xml
python3 make_cs2_macro.py --all --sens 1.5 --outdir my_cs2_macros
```

- `--weapon`: key from this list: `ak47`, `m4a1`, `m4a1_silencer`, `galilar`, `famas`, `aug`, `sg556`, `mac10`, `mp9`, `mp7`, `mp5sd`, `ump45`, `p90`, `bizon`, `m249`, `negev`, `cz75a`.
- `--sens`: your in-game Counter-Strike sensitivity (default 1.0).
- `--dpi` and `--cm360`: optional instead of `--sens`. Give your mouse DPI and the cm of mouse travel for a 360 turn; `--cm360` overrides `--sens`.
- `--strength`: fine tune. Start at 1.0; try 0.8 to 1.2. Raise it if the spray still climbs, lower it if the spray goes down.
- `--version 3` for Synapse 3 (default is 4).
- `--all --outdir CS2_Macros` rebuilds the whole pack.

Fire at a wall from about 10 m while standing still and look at the bullet line. A level, tight line means the pull is right.

## Notes

- The macro holds the left mouse button for the whole magazine. If you tap the side button, the gun still fires all rounds in the magazine.
- The pattern only applies while you stand still. Moving adds spread, and the macro cannot correct that.
- The scoped AUG and SG 553 use a different spray pattern. This pack uses the normal (unscoped) pattern.
- The macro sends the left click itself and moves the mouse, so it can break the rules of some servers (for example FACEIT or ESEA) and VAC-protected matches are not a good place for it. Use it at your own risk.
- Some Synapse 4 versions had a bug where relative mouse movement does nothing or jumps to the corner. If the crosshair does not move, update Synapse first.
- The files were checked for valid XML syntax only. They were not tested in Synapse or in the game here.
