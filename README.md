# Catoptrum — Archipelago Multiworld

Official [Archipelago](https://archipelago.gg/) multiworld integration for **[Catoptrum](https://effigy-analytics.com/studios/catoptrum)** — play Catoptrum in a shared multiworld alongside friends playing Hollow Knight, Ocarina of Time, Balatro, Stardew Valley, or any other Archipelago game!

### Quick Links
- **Live Interactive YAML Generator:** [effigy-analytics.com/studios/catoptrum/archipelago](https://effigy-analytics.com/studios/catoptrum/archipelago)
- **Download `catoptrum.apworld`:** [Latest Release](https://github.com/effigy-analytics/catoptrum-archipelago/releases/latest) *(also bundled natively inside Catoptrum under **Settings → Mods → Archipelago → Export APWorld**)*
- **Friend Quick-Start Guide:** [FRIEND_GUIDE.md](FRIEND_GUIDE.md)
- **Starter Player YAML:** [Catoptrum_Friend_Template.yaml](Catoptrum_Friend_Template.yaml)

---

## Joining a Multiworld (Players — Zero Setup Required)

You do **not** need Python, Git, or any external client. Catoptrum has a native Archipelago client built right in!

1. **Generate your Player YAML** (pick one):
   - Use the **[Web YAML Generator](https://effigy-analytics.com/studios/catoptrum/archipelago)**, pick a preset, enter your slot name, and click **Download .yaml**.
   - Or open **Settings → Mods → Archipelago** inside Catoptrum → **Options** tab → **Room** tab → **Export Player YAML**.
   - Or download [Catoptrum_Friend_Template.yaml](Catoptrum_Friend_Template.yaml) and change `name: YourNameHere` to your name.
2. **Send your `.yaml` to the Host.**
3. **Connect when the room is live:**
   - Start a fresh save slot in Catoptrum.
   - Copy `host:port YourSlotName` (e.g. `archipelago.gg:38281 Alex`) to your clipboard.
   - Open **Settings → Mods → Archipelago** → click **Paste Room** → click **Connect**.
   - *(Streaming? Toggle **Streamer Mode** to mask host, port, and password on screen.)*

---

## Hosting a Multiworld (Host Setup)

1. Download `catoptrum.apworld` from the **[Latest Release](https://github.com/effigy-analytics/catoptrum-archipelago/releases/latest)** (or export it inside Catoptrum via **Settings → Mods → Archipelago → Export APWorld → Open Export Folder**).
2. Drop `catoptrum.apworld` into Archipelago 0.6.x's `custom_worlds/` folder (or double-click it if Archipelago Launcher is installed).
3. Place everyone's `.yaml` files into Archipelago's `Players/` folder and run **ArchipelagoGenerate**.
4. Upload the generated `.zip` to [archipelago.gg/uploads](https://archipelago.gg/uploads) (or host locally with `ArchipelagoServer`) and share the `host:port` with your friends.

---

## PopTracker Pack

Load the [`poptracker/`](poptracker/) folder in [PopTracker](https://github.com/black-sliver/PopTracker) for a compact Chapter Keys & Trials auto-tracker. Catoptrum also includes a built-in **Tracker** tab right inside **Settings → Mods → Archipelago**.

---

## Local Verification (Contributors)

```bash
python3 -m unittest catoptrum/tests/test_world_contract.py -v
python3 scripts/build_apworld.py
```
