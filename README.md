# Ashen (N-Gage): cheat codes and cheat menu

**Developed by RazvanG** · [github.com/razvang-dev](https://github.com/razvang-dev)

Ashen has five known cheat codes. This repository has two more things:

- **A sixth code** for Auto Aim. It works in the untouched retail game, but only with a second key held down.
- **A patch** that adds Cheats to the main menu and the pause menu, with ten switches. Four of them cannot be turned on in the retail game.

![Main menu and pause menu with Cheats, the ten switches, and a level with all weapons and the FPS counter](docs/preview.png)

*The patched game: main menu, pause menu, the switches, and Chapter 4 with All Weapons and Show FPS on.*

**This repository does not contain the game.** For the patch you need your own dump of retail version 1.06.

## Contents

1. [Quick start](#quick-start)
2. [The codes](#the-codes)
3. [The cheat menu](#the-cheat-menu)
4. [Installing the patch](#installing-the-patch)
5. [What was found](#what-was-found)
6. [How the patch works](#how-the-patch-works)
7. [What was tested](#what-was-tested)
8. [Technical reference](#technical-reference)
9. [Credits](#credits)

## Quick start

**Without the patch:** pause a level, **hold 1**, and type **9 4 2**. Auto Aim is on. Do the same again to turn it off.

**With the patch:**

1. Run `python add_cheat_menu.py DUMP.zip`
2. Load the new zip in the emulator.
3. Pause a level and open **Cheats**. No code is needed.

## The codes

These work in the untouched game.

| Code | Where | What it does |
|---|---|---|
| 2 4 3 2 8 | main menu | Opens the Cheat Menu: any chapter, God mode, Infinite Ammo |
| 4 8 6 6 2 | main menu | All weapons |
| 4 8 6 2 7 | main menu | Infinite clips |
| 4 6 2 6 6 | main menu | Infinite ghost vision |
| 6 7 6 8 7 | main menu | Unlocks all single-player maps |
| **hold 1, then 9 4 2** | **pause menu** | **Auto Aim** |

- **The first five were already known.** The last one was found in the program for this project.
- **Release 1 at the end.** Without 1 held down, 9 4 2 does nothing.
- **Type a code again** to turn it off. This is true for weapons, clips, ghost vision and Auto Aim.
- **In the Cheat Menu, use left and right** to change God mode and Infinite Ammo, not 5. See [What was found](#what-was-found).

## The cheat menu

**Main menu > Cheats** opens the original Cheat Menu. **More Cheats** at the end of it opens the page with the switches.

**Pause menu > Cheats** opens the page with the switches directly. Changes work at once, in the level you are playing.

Use **left** and **right** to change a switch.

| Switch | In retail | What it does |
|---|---|---|
| God Mode | Cheat Menu | You cannot die |
| Infinite Ammo | Cheat Menu | Shooting uses no ammo |
| All Weapons | code | Gives you every weapon |
| Infinite Clips | code | Reloading uses no clips |
| Ghost Vision | code | Ghost vision (key 1) never runs out |
| Auto Aim | code, hold 1 | The crosshair moves onto the enemy in front of you |
| **Invisible** | **no** | Enemies do not notice you |
| **5x Damage** | **no** | Your shots do five times the damage |
| **Enemy Rush** | **no** | Every enemy in the level comes for you |
| **Show FPS** | **no** | Frames per second, in the top left corner |

- **Invisible** works on enemies that have not seen you yet. The ones already attacking you do not stop.
- **All Weapons** stays until the end of the level if you turn it off.
- **Auto Aim** needs an enemy close to the middle of the screen.
- **All switches are off** every time the game starts.
- **Your score:** the game remembers that you used cheats and sets the result of the chapter to 0. The retail game does this for its codes too. Show FPS does not count as a cheat.

## Installing the patch

You need [Python](https://www.python.org/downloads/) 3.8 or newer and your own dump of retail version 1.06, as a `.zip` or a folder. There is nothing else to install.

1. Open a terminal in the folder with `add_cheat_menu.py` and run:

   ```
   python add_cheat_menu.py DUMP.zip
   ```

   On macOS and Linux the command may be `python3`.

2. You get a new zip next to your dump, with `(Cheat Menu)` in its name. To choose the name yourself, add `-o OUTPUT.zip`.
3. Load the new zip as usual, for example by importing it in [Project ITERUM](https://github.com/razvang-dev/project-iterum).

The script checks the game first and stops if it is another version. Your dump is only read, never changed.

The finished zip contains the full game. If you want to share the mod, share the script instead.

**On a real N-Gage:** not tested.

**To undo the change:** use your original dump again.

## What was found

**A code that needs two hands.** The game has two lists of codes: one for the main menu and one for the pause menu. The second list has only one code, 9 4 2, and it is the only code with an extra condition: key 1 must be held down.

**Three cheats nobody could reach.** Invisible, 5x Damage and Enemy Rush are complete. The game checks them while you play, and it even has the functions that turn them on. Nothing in the retail version calls these functions.

**An FPS counter.** It is complete too, but the game only ever turns it off.

**A mistake in the original Cheat Menu.** Key 5 changes God mode and Infinite Ammo, but the screen still shows the old value. Press 5 and it says No while the cheat is on. The patch removes this: only left and right change a value.

**Some cheats wait for the next level.** The retail game gives you God Mode, Infinite Ammo and All Weapons when a level starts. The patch also applies them when you change the switch.

## How the patch works

**The new lines** in the menus are made with the game's own functions, so they look and work like the others.

**The new page** uses a place in the game's table of screens that was empty.

**The switches** change the same values as the codes. When you change one during a level, the new code also updates the player. For All Weapons it calls the game's own function that gives all weapons.

**The names** are always in English. Invisible, 5x Damage and Enemy Rush are not original names, because the game has no text for them.

## What was tested

All tests ran in Project ITERUM v0.51.1 for Linux, as an N-Gage QD (RH-29) with firmware V04.10.

**Retail, untouched:**

- 2 4 3 2 8 opens the Cheat Menu.
- 9 4 2 with 1 held down turns Auto Aim on and off. Without 1 nothing changes. This was checked in the memory of the game.
- The other codes were read from the program, not typed.

**Patched:**

- The menus, the page and all ten switches, from the main menu and in the middle of a level.
- God Mode: enemies attacked for 30 seconds with almost no health left, and the player did not die.
- Infinite Ammo, All Weapons, Infinite Clips, Ghost Vision and Show FPS.
- Auto Aim: the crosshair moves onto the enemy.
- Invisible: a walk in Chapter 4 that kills the player without it does no damage with it.
- Enemy Rush: enemies open doors and come to a player who stands still.

**Not tested:**

- How much 5x Damage really does. The number comes from the code.
- The result at the end of a chapter. This was also read from the code.
- Multiplayer. The game ignores all the cheats there, by its own checks.
- Other languages than English
- A real N-Gage or N-Gage QD, and the original N-Gage (NEM-4) in the emulator

## Technical reference

### Files

| `6r21.app` | Size | SHA-256 |
|---|---|---|
| Retail 1.06 | 1,009,512 | `e4faf7c1e2304e1d5c64ed8249576bf1957e4d2fb87e6182d1613e26fbde4d6c` |
| Patched | 1,010,640 | `ffdc2a73e11027c5aad3c9badba50bbc623b980099afc0da0646b3f5a39134c0` |

### Format of the program

`6r21.app` is an ordinary EPOC E32 program and is not compressed. The code starts at offset `0x7C` in the file and at address `0x10000000`. All addresses below are for that base.

### Changed instructions

Bytes are in file order.

| Address | Offset | Before | After | Purpose |
|---|---|---|---|---|
| `0x10019390` | `0x01940C` | `18209fe5` | `196603ea` | Main menu: add Cheats |
| `0x100196F4` | `0x019770` | `2830a0e3` | `2030a0e3` | Cheat Menu: start higher, for one more line |
| `0x100197B0` | `0x01982C` | `8930a0e3` | `023ca0e3` | God mode: key 5 no longer changes it |
| `0x1001985C` | `0x0198D8` | `8a30a0e3` | `023ca0e3` | Infinite Ammo: the same |
| `0x100198C4` | `0x019940` | `28209fe5` | `d36403ea` | Cheat Menu: add More Cheats |
| `0x1001C320` | `0x01C39C` | `0c209fe5` | `465a03ea` | Pause menu: add Cheats |
| `0x10021A10` | `0x021A8C` | `3c2b0210` | `e02c0f10` | Screen `0x3B`: the new page |
| `0x10022FE4` | `0x023060` | `062046e2` | `983f03ea` | Menu events: handle the new ones |

### New code

1,128 bytes at `0x100F2BFC`, right after the original code. The code size, the start of the imports and relocations, and the checksum in the header are adjusted. The ARM source is at the end of the script. The code needs no relocations.

### Functions

| Function | Address |
|---|---|
| Compare the pressed keys with the codes | `0x1008F0EC` |
| Codes in the main menu | `0x100252F4` |
| Code in the pause menu | `0x100255CC` |
| Main menu | ends at `0x10019390` |
| Cheat Menu | `0x100196AC` |
| Pause menu | `0x1001C178` |
| Menu events | `0x10022FC4` |
| Give all weapons | `0x1004857C` |
| Turn on Invisible | `0x100481EC` |
| Turn on 5x Damage | `0x100481A0` |
| Turn on Enemy Rush | `0x10048154` |

The codes for the main menu are at `0x100C52A0` and the one for the pause menu is at `0x100C536C`, one word for each key.

### Values in memory

Offsets in the main game object. Each switch is one byte, 1 is on.

| Value | Offset |
|---|---|
| God Mode | `0x17BF8` |
| Infinite Ammo | `0x17BF9` |
| Infinite Clips | `0x17BFA` |
| Ghost Vision | `0x17BFB` |
| All Weapons | `0x17BFC` |
| Auto Aim | `0x17BFD` |
| Invisible | `0x17BFE` |
| 5x Damage | `0x17BFF` |
| Enemy Rush | `0x17C00` |
| Cheats were used | `0x17C01` |
| Show FPS | `0x2905F` |

## Credits

**RazvanG**: research, development, game dumps and Project ITERUM · [github.com/razvang-dev](https://github.com/razvang-dev)

All testing was done in Project ITERUM.

This is an unofficial, non-commercial fan project. Ashen, N-Gage and all original game content belong to their respective owners.
