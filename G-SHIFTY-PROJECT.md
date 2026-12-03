# G-Shifty --- Project Overview

> **Defy Gravity. Shift Your World.**\
> A 2D gravity-reversal platformer being developed with Python and
> Pygame for GitHub Game Off 2026.

## 1. Project at a glance

  Item                 Details
  -------------------- -----------------------------------------------------
  Project name         **G-Shifty**
  Repository name      `g-shifty`
  Game genre           2D platformer
  Core mechanic        Gravity reversal between opposing platform surfaces
  Theme                **SHIFT**
  Engine / framework   Python + Pygame
  Target event         GitHub Game Off 2026
  Licence              GNU General Public License v3 (GPLv3)
  Current stage        Initial repository setup

G-Shifty is a 2D platformer built around one central mechanic: the
player can reverse gravity to move between two opposing platform
surfaces. The game will first be developed as a straightforward
platformer; the gravity-shift mechanic will be added after the basic
movement and collision systems work reliably.

## 2. Concept and gameplay

The game takes place in a single play area with two opposing surfaces:

-   A lower surface, where the player can move and jump under normal
    gravity.
-   An upper, inverted surface, which acts as the opposing route.

The upper platforms are not a second independent world floating
alongside the lower one. They form the opposing side of the same play
space.

When the player activates **SHIFT**, gravity reverses:

-   Normal gravity pulls the player downward, towards the lower surface.
-   Reversed gravity pulls the player upward, towards the upper surface.
-   Horizontal movement remains the same.
-   The environment and platforms stay stationary; the game does **not**
    rotate the entire world.

The player uses both surfaces to navigate the level. Level layouts can
use different platform arrangements, gaps and obstacles on each side so
that choosing when to shift becomes part of solving the level.

### Core gameplay loop

1.  Move across the current platform surface.
2.  Jump over gaps or obstacles.
3.  Decide when to activate SHIFT.
4.  Reverse gravity and travel towards the opposing surface.
5.  Continue navigating using the other route.
6.  Reach the level's goal.

The exact level objectives, hazards, collectibles and progression system
can be designed as the prototype develops.

## 3. Design principles

The project should follow a few practical principles:

-   **Readable gameplay:** Players should understand which surface they
    are attached to and which way gravity is pulling.
-   **Responsive controls:** Movement and jumping should feel
    predictable.
-   **Purposeful shifting:** Reversing gravity should help solve
    traversal challenges, rather than being only a visual effect.
-   **Stationary environment:** The platforms and level geometry remain
    in place when gravity changes.
-   **Gradual development:** Build and test the ordinary platformer
    before adding the central mechanic.
-   **Manageable scope:** Prefer a small, polished playable game over
    many unfinished features.

## 4. Planned controls

These are the intended keyboard controls and may be adjusted during
development.

  Key       Action
  --------- -----------------
  `A`       Move left
  `D`       Move right
  `SPACE`   Jump
  `SHIFT`   Reverse gravity
  `ESC`     Pause

The control scheme should be documented again in the in-game
instructions once implemented.

## 5. Development roadmap

### Phase 1 --- Basic platformer

Build a normal platformer without gravity reversal.

-   [ ] Create the Pygame window and main game loop.
-   [ ] Add a controllable player.
-   [ ] Implement horizontal movement.
-   [ ] Implement gravity and falling.
-   [ ] Implement jumping.
-   [ ] Add platform collision detection.
-   [ ] Prevent the player from passing through platforms.
-   [ ] Add a basic test level.
-   [ ] Tune movement, jump height and game feel.

**Phase 1 is complete when:** the player can move, jump, land on
platforms and navigate a simple test level reliably.

### Phase 2 --- Gravity reversal

Introduce the defining G-Shifty mechanic.

-   [ ] Add a second, opposing platform surface.
-   [ ] Implement a gravity direction/state.
-   [ ] Make SHIFT reverse the gravity direction.
-   [ ] Make the player interact correctly with the upper and lower
    surfaces.
-   [ ] Keep horizontal movement consistent in both gravity states.
-   [ ] Handle jumping and landing while gravity is reversed.
-   [ ] Prevent unintended repeated or invalid shifts.
-   [ ] Add clear visual feedback for the current gravity direction.

### Phase 3 --- Level design

Build levels that make meaningful use of both surfaces.

-   [ ] Design routes across the lower and upper surfaces.
-   [ ] Add gaps and obstacles that encourage shifting.
-   [ ] Introduce level goals and completion.
-   [ ] Test whether shifts feel useful, understandable and fair.
-   [ ] Adjust level difficulty progressively.

### Phase 4 --- Presentation and polish

-   [ ] Add final or placeholder-to-final sprites.
-   [ ] Add backgrounds and visual effects.
-   [ ] Add sound effects and music where appropriate.
-   [ ] Create menus and pause/game-over screens.
-   [ ] Add level transitions.
-   [ ] Test performance and fix bugs.
-   [ ] Prepare a playable release build.

The roadmap is a plan, not a promise that every item will be included in
the final Game Off submission. Scope can be adjusted as the game
develops.

## 6. Technology

-   **Python** --- primary programming language.
-   **Pygame** --- window, input, game loop, drawing, audio and other
    game functionality.
-   **Git** --- version control.
-   **GitHub** --- source-code repository and project history.

The first prototype should avoid unnecessary architecture. Modules
should be separated when doing so makes the code easier to understand,
test or maintain.

## 7. Possible project structure

The repository can grow towards a structure like this:

``` text
g-shifty/
├── assets/
│   ├── sprites/
│   ├── backgrounds/
│   ├── sounds/
│   └── fonts/
├── src/
│   ├── player.py
│   ├── platform.py
│   ├── level.py
│   └── game.py
├── levels/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── main.py
```

This is a suggested structure, not a requirement to create every file
immediately. Start with the smallest working prototype and introduce
modules as they become useful.

## 8. Licensing

G-Shifty is intended to be distributed under the **GNU General Public
License, version 3 (GPLv3)**. The repository's `LICENSE` file contains
the licence text.

In broad terms, GPLv3 permits people to use, study, modify and
redistribute the covered software, including for commercial purposes.
When someone distributes a covered modified version, GPLv3's conditions
require them to preserve the relevant freedoms and provide the
corresponding source code under the licence.

Before adding SPDX identifiers to source files, choose the exact licence
expression:

-   `GPL-3.0-only` --- GPL version 3 only.
-   `GPL-3.0-or-later` --- GPL version 3 or a later version.

The project should also track the licences and attribution requirements
of third-party fonts, images, sounds, libraries and other assets. The
project's GPL licence does not automatically relicense assets that have
separate terms.

## 9. Current repository status

At the time this overview was written, the repository has been
initialized with:

``` text
g-shifty/
├── .gitignore
├── LICENSE
└── README.md
```

The repository has an initial commit on the `main` branch. The playable
game and asset directories have not yet been added.

**Current milestone:** create a minimal Pygame window and begin
implementing the basic platformer.

## 10. Development approach

A useful development cycle for each feature is:

1.  Implement one small feature.
2.  Run the game and test it.
3.  Fix problems before adding another feature.
4.  Commit the working change with a clear commit message.
5.  Update this overview or the README when the project's design or
    status changes.

Suggested commit-message examples:

``` text
feat: add basic player movement
feat: implement gravity
feat: add jumping mechanics
feat: implement platform collisions
feat: add gravity reversal
```

## 11. Project identity

**G-Shifty** is a compact platformer about changing the direction of
gravity to discover and navigate opposing routes. Its central design
idea is simple: the player does not rotate the world; the player changes
which surface gravity pulls them towards.

The goal is to make that one mechanic clear, satisfying and essential to
the level design.
