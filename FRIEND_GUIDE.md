# Playing Catoptrum in Archipelago — Friend Quick-Start

Welcome to the Catoptrum Archipelago playtest! You do **not** need Python, Git, or any command-line tools to play.

---

## Before We Start (Send Your YAML to the Host)

Pick whichever is easier:

- **Option A (Fastest — 15 seconds):**
  1. Open `Catoptrum_Friend_Template.yaml` in any text editor (Notepad / TextEdit).
  2. Change `name: YourNameHere` to your slot name (e.g. `name: Alex`).
  3. Send the file back to the host.
- **Option B (Inside Catoptrum):**
  1. Launch Catoptrum → open **Settings → Mods → Archipelago**.
  2. Pick a **Preset**, **Chapter Keys**, and **DeathLink** setting.
  3. Click **Export Player YAML**, then **Open Export Folder**, and send `<YourName>_Catoptrum.yaml` to the host.

*(Only the **Host** needs `catoptrum.apworld` — they can click **Export APWorld** → **Open Export Folder** in Catoptrum and drop `catoptrum.apworld` into Archipelago's `custom_worlds/` folder.)*

---

## Joining the Multiworld Room

Once the host posts the room address (for example: `archipelago.gg:38281`):

1. **Create or load a fresh Save Slot** in Catoptrum (multiworld play disables Steam achievements on that slot, keeping your normal save untouched).
2. **Copy this line to your clipboard** (replace with the host's address and your slot name):
   ```text
   archipelago.gg:38281 YourSlotName
   ```
   *(If the room has a password, add it at the end: `archipelago.gg:38281 YourSlotName RoomPassword`.)*
3. In Catoptrum, open **Settings → Mods → Archipelago**.
4. Click **Paste Room** — you should see `Room: archipelago.gg:38281 | Slot: YourSlotName`.
   - *(Streaming? Click **Streamer Mode** to mask the host, port, and password on screen.)*
5. Click **Connect**! The top line will switch to **`[Connected]`**.
6. Press **Esc / B** to close the overlay and start playing!

---

## What Sends Checks & When Items Arrive

- **Checks sent automatically:** Clearing Readings, earning 2-star/3-star results (if enabled), clearing Trials, buying Shop items, unlocking Divination nodes, and unlocking Milestones.
- **Items from friends:** Arrive automatically at safe points (between Readings, in the Grimoire/Shop/Divination, or on the Results screen — never mid-guess) with a notification toast.
- **Reconnecting later:** Your room address & slot name are saved automatically (`ap_room_config.txt`). Just open **Settings → Mods → Archipelago** and click **Connect**.

---

## Copy-Paste Discord Message for the Host

```text
Hey everyone! We're testing Catoptrum in Archipelago!

1. Grab `Catoptrum_Friend_Template.yaml`, change `YourNameHere` to your name, and drop it back here (or export your own inside Catoptrum under Settings -> Mods -> Archipelago -> Export Player YAML).
2. Once I post the room address (`host:port`), start a fresh save slot in Catoptrum.
3. Copy `host:port YourName` to your clipboard -> open Settings -> Mods -> Archipelago -> click **Paste Room** -> click **Connect**!
```
