# HyperZone Recomp (v1.0)

An unofficial PC port of the SNES game **HyperZone (USA)**, made by static recompilation: the
game's 65816 code is translated to C and compiled into a native Windows program. The SNES
graphics (PPU), DMA and sound (SPC700 + DSP) chips are provided by an enhanced copy of
[LakeSnes](https://github.com/angelo-wf/LakeSnes) (MIT).

**No game data is included.** You need your own ROM dump. The build turns it into
`HyperZone.exe` on your PC; `gen/` and `build/` contain code derived from the ROM, so don't share them.

## Features
- Native x64 executable (OpenGL 3.3), the game logic runs as recompiled C
- **True widescreen** 16:10 / 16:9: the Mode 7 floor and ceiling, the horizon strip and the
  enemies, shots and scenery sprites all reach the screen edges. The HUD stays centred. On the
  intro and title, the HAL logo and the zooming Z stay inside the original 4:3 picture, while the
  HAL card's blue bands and the title's starfield fill the whole screen (solid colour bands at the
  picture's edge are continued to the screen edge).
  Each part can be turned on or off on the *Widescreen* page
- **Window modes**: windowed, borderless fullscreen, exclusive fullscreen (pick the display
  mode), window size presets
- **Render resolution** up to 4K (Native / 720p / 1080p / 1440p / 2160p): the game and the
  screen effects are drawn at that resolution and scaled to the window
- **60-120 fps and higher**: *Motion interpolation* (on by default, needs a 90 Hz+ display)
  draws in-between frames by blending the Mode 7 camera, scroll positions and sprite positions
  of two game frames, so the course, enemies and your ship move smoothly at 120/144/240 Hz.
  The game logic still runs at 60 Hz, as on the console. Frame pacing locks to
  60/120/180/240 Hz displays; black frame insertion is available on 120 Hz+
- **CRT shaders**: CRT aperture grille, slot mask, shadow mask (with curvature), scanlines, LCD
  grid, composite video, with adjustable scanlines, mask, curvature, bloom, vignette and
  phosphor persistence. Upscaling filters, colour profile, brightness/contrast/saturation/gamma
- Aspect ratio 4:3 (original TV) / square pixels / stretch, integer scaling, blurred-game border
- **Remove sprite limit**, **fast CPU** option (less slowdown)
- Keyboard + any SDL-supported gamepad (Xbox, PlayStation, Switch Pro...), all rebindable in game,
  two keys per button, analog stick as D-pad
- Save states (F5 / F7), screenshots (F12), fast forward (hold Tab)
- **Extras** (Settings > Extras): *View box*, *View cartridge* and *View manual* show the box,
  the Game Pak and the 16-page instruction booklet in 3D. Drag to turn, right-drag to pan, wheel
  to zoom; the manual's pages turn with a click, Space or A. *Controls* lists everything for
  mouse, keyboard and controller. Esc / F2 / B returns to the Extras page.

## Building
You need:
- Windows 10/11 x64
- **Visual Studio 2022 Build Tools** (free, or any Visual Studio 2022 edition): in the
  installer pick *Desktop development with C++* and make sure **C++ CMake tools for Windows**
  and **C++ Clang tools for Windows** are ticked
- **Python 3.8+** from python.org (tick *Add python.exe to PATH* when installing)
- Your own **HyperZone (USA)** ROM (SHA-1 `2d9c6ce1613b2180ce6a3cd4603e1ecf10f2bac6`;
  headered .smc files are accepted)

### With the builder
1. Unzip the release (or clone the repository) anywhere; a short path is safest.
2. Put your ROM in that folder (any file name: the builder recognises it by its header) and run
   **Builder.exe**. The ROM is filled in for you; otherwise click *Browse...* to pick it.
3. The game is built into the same folder by default; *Browse...* next to *Output folder*
   picks another place.
4. Click **Build**. The first build takes a few minutes; the log is shown and saved to
   `builder_log.txt`. At the end, click **Play**.

The output folder gets `HyperZone.exe`, `SDL2.dll`, the `extras\` pictures and a
`hyperzone.ini` that points at your ROM. `builder\build_builder.bat` rebuilds Builder.exe, and
`tools\make_release.ps1 [version] [folder]` packs the release zip (nothing from the ROM).

### From the command line
```
build_game.bat "C:\path\to\HyperZone (USA).sfc" ["C:\Games\HyperZone"]
```
does the same as the builder (without an output folder, the game goes next to the script). For development, `build.bat "C:\path\to\HyperZone (USA).sfc"`
builds `build\Release\HyperZone.exe` and `hz_selftest.exe` in place and remembers the ROM path
(`rom_path.txt`). While you play, the game notes any code it had to interpret in
`entries_found.txt`; building again picks those up and recompiles them too.

### Extras (box, cartridge, manual)
The 3D viewer reads its files from `extras\` (next to the exe, or in the source tree).
`python tools\prepare_extras.py` makes them from `box art\`:
- the six box faces from `box art\upscale` (the left side is turned the right way up)
- the manual pages from `box art\manual.pdf`, taken as they are
- the cartridge model from `box art\cartridge\*.blend`, with `label.jpg` pasted over its
  placeholder label

The script needs Python 3.14+ (for `compression.zstd`), Pillow, numpy and pypdf; Blender isn't
needed. `build_game.bat` copies `extras\` to the output folder when it's there.

## Playing
Run `HyperZone.exe`. A hint at the start shows how to open the settings. It finds the ROM from `hyperzone.ini`, the command line, or a
file picker on first start.

| Action | Keyboard | Gamepad |
|---|---|---|
| D-pad | Arrow keys | D-pad / left stick |
| B / A / Y / X | Z / X / A / S | A / B / X / Y (SNES layout) |
| L / R | Q / W | LB / RB |
| Start / Select | Enter (or Space) / Right Shift | Start / Back |
| Settings menu (open / close) | F2 (or Esc) | L3 + R3 (click both sticks), or Guide |
| Fullscreen toggle | F11 or Alt+Enter | |
| Save / load state | F5 / F7 | |
| Fast forward | hold Tab | |
| Screenshot | F12 (saved to `screenshots\`) | |

The settings menu is a 4:3 panel (centred on widescreen windows). It pauses the game and holds every option, plus save/load state,
**Restart game** (a full power cycle) and **Close game**, both with a confirmation.
In the menu: arrows / D-pad to move, Enter / A to select, Left/Right to change a value,
Esc / Backspace / B to go back. Controls and hotkeys are rebound on the *Keyboard*, *Gamepad*
and *Hotkeys* pages; F2 and Esc always open the menu. Settings are saved to `hyperzone.ini` next to
the exe; delete it to get the defaults back (borderless fullscreen, 16:9 widescreen, no CRT
effect, motion interpolation on).

The menu uses the game's own title-menu font: the 16x16 letters and the arrow cursor are
unpacked at startup from the game's compressed title graphics, and the digits come from its
in-game text font. The game has no 0 or 8 there, so 0 uses the letter O and 8 is put together
from the 9 and the 6. Nothing from the game is stored in the source.
HyperZone's title menu makes no sound, so the menu plays an in-game sound effect instead
(sound command `$10`, a short beep). It is made by the game's own sound driver on a scratch
copy of the sound chip, with the music and engine sound muted, once gameplay has started,
and saved as `menusound.bin`. Later starts have it from the first frame.

## How it works
- `tools/recomp.py` walks the code from the reset/NMI/IRQ vectors (plus the entry points in
  `config/entries.txt`), tracks the 8/16-bit register modes, and emits every basic block as a C
  function in `gen/`. `src/rt.c` dispatches the blocks and runs anything not recompiled on
  LakeSnes's interpreter, logging its address for the next build.
- `hz_selftest.exe "path\to\rom.sfc"` runs every recompiled block against the interpreter from
  random CPU states and compares registers, flags and memory.
- **Widescreen.** The PPU draws extra columns on each side. HyperZone switches PPU modes down the
  screen (HUD in mode 1, ceiling in Mode 7, horizon strip in mode 1, floor in Mode 7). Mode 1
  lines after the first Mode 7 line are extended, so the HUD stays centred. The game drops
  sprite pieces whose X is past the right screen edge; the hook at `009DE2` in
  `config/imm_overrides.txt` lets pieces through that land in the right side area.
- **Motion interpolation.** The PPU records its per-line registers and OAM for the last two
  frames. Between frames it re-renders the newest frame with the Mode 7 matrix and origin,
  the BG scroll and matching sprites moved part of the way from the frame before. Lines whose
  mode differs between the two frames, layers whose map/tiles/enables changed or that jumped
  more than 48 px, Mode 7 cuts (matrix change over ~25%), sprites that changed, and colours
  stay as in the newest frame.
- **Gameplay vs. intro.** A frame counts as gameplay when a mode 1 line (the HUD) is drawn
  before the first Mode 7 line, in that frame or the one before. Outside gameplay, sprites,
  Mode 7 and 64-tile-wide maps are kept out of the side areas.
- Test mode (no window): `HyperZone.exe rom.sfc --test --defaults --out=t/x --frames=N
  --dump=f1,f2 --press=START@500+4,B@1000+600`. `--interp` also saves the interpolated
  half-frame for each dump. `--trace=FROM-TO` logs I/O writes with the instruction address,
  `--watchw=LO-HI` adds WRAM writes to the trace, `--pclog=PC@ADDR,...` logs registers and
  WRAM words whenever PC is reached, and `--watchsfx` logs sound commands.
  `tools/hal_decomp.py` unpacks the game's compressed graphics.

## Known limitations
- Tested headless through the title, menus and the first area. Later areas and bosses haven't
  been played through on this port yet. If something draws wrong in the side areas, turn off
  that part on the *Widescreen* page.
- In the side areas, the game's own culling can drop an object that a widescreen view
  could still show, mainly at the far edges.
- Motion interpolation needs a 90 Hz or faster display, and is off while paused, during fast
  forward and with black frame insertion.

## License
The recompiler, runtime and tools are MIT licensed (see `LICENSE`). HyperZone itself, including its
box art and manual, belongs to its owners; no ROM is included. LakeSnes is MIT, SDL2 is zlib.
