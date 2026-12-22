# Room source

Every picture in the game is a 3D scene built in Python and rendered with Blender. These are the scripts that build them.

## Set up

Needs Python 3.13. Blender comes in as a Python package, so you do not have to install it separately.

    python3.13 -m venv venv
    venv/bin/pip install -r requirements.txt
    venv/bin/python names.py

## Change a room

1. Edit it. The rooms are in `rooms.py`. The puzzle close-ups, movable pieces and inventory icons are in `puz.py`.
2. Preview it: `venv/bin/python render.py den -p` writes quick pictures to `prev/`.
3. Render it: `venv/bin/python render.py den` writes the final pictures and click areas to `out/`.
4. Put it in the game: `venv/bin/python pack.py` updates `../data.js` and leaves every other room alone.
5. In `../index.html`, raise the number in `?v=6` on the script lines so browsers fetch the new files.

A room takes a few minutes on four processor cores. The whole house takes about an hour.

## Files

- `kit.py`: materials, basic shapes, cameras, click areas
- `furn.py`: furniture, wallpaper, paintings and paper textures
- `rooms.py`: the rooms, grounds, cellar, cave and title scene
- `puz.py`: puzzle boards, pieces and item icons
- `render.py`, `names.py`, `pack.py`: the steps above
- `single.py`: builds `../greywater-sigil.html`, the one-file offline version
- `tests/`: a full playthrough by mouse, or by touch with `--tall` or `--side`, and checks of the endings, saves and touch. They need Node and Playwright, and they contain every solution.
