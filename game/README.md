# THE DAY THAT NEVER ENDED — TP 6 Design Patterns Homework

## Implemented Design Patterns (3 of 6 Required — Book pp. 133–134)

1. **Strategy Pattern (`patterns/shooting_strategy.py`, `models/player.py`, `models/projectile.py`)**
   - Dynamically changes the player's shooting method at runtime:
     - `SingleShotStrategy` (`1`) — standard single projectile
     - `BurstFireStrategy` (`2`) — 3-projectile spread burst
     - `RapidFireStrategy` (`3`) — fast fire rate with reduced cooldown
     - `CircularFireStrategy` (`4`) — 8 projectiles in a 360° ring
   - Press **`Q`** to cycle or **`1`–`4`** to select directly.

2. **Observer Pattern (`patterns/shooting_observer.py`, `controllers/game_controller.py`, `views/hud_view.py`)**
   - `ShootingEventSubject` broadcasts shooting events to 3 independent observers:
     - `SoundSystemObserver` — plays synthesized shooting sound effects adapted to the current theme
     - `AmmoSystemObserver` — tracks ammo (`30` rounds), auto-reloads when empty, or reloads on **`K`**
     - `InfoPanelObserver` — tracks shots fired and live status displayed on `HUDView`

3. **Facade Pattern (`patterns/theme_facade.py`, `factories/theme_factory.py`, `views/*`)**
   - `ThemeFacade.apply_theme()` / `ThemeFacade.next_theme()` provides a single interface to switch themes across background, player tint, monsters, bullets, rewards, and sound pitch.
   - Available themes: **Frozen Town**, **Crimson Dusk**, **Emerald Night** (press **`T`** anytime to switch).

## Controls
- **Move**: `A`/`D` or `Left`/`Right`
- **Jump**: `Space`, `W`, or `Up`
- **Shoot**: `J`
- **Switch Shooting Mode (Strategy)**: `1`, `2`, `3`, `4`, or `Q`
- **Reload Ammo (Observer)**: `K`
- **Switch Theme (Facade)**: `T`
- **Interact (Exit Door)**: `E`

## Run
```bash
python3 main.py
```