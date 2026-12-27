# AYastrebov's Sensus apps

Apps for Volvo Sensus head units (IHU), for [Homebrew](https://github.com/aaayd/SPAppstore), the app installer that runs on the unit.

> [!CAUTION]
> **Unofficial software can permanently damage a head unit.** You use this at your own risk, without any warranty. **Use it only while parked.**

**These are betas.** What has been tried in a car so far:

| | IHU 3.2 | IHU 3.0 | IHU 3.1 |
|---|---|---|---|
| Slint Showcase | 0.1.0 worked in one car; no report yet that names a later version | not tried | not tried |
| Stopwatch | not tried | not tried | not tried |
| Files | not tried | not tried | not tried |
| NES Player | not tried | not tried | not tried |
| DIM Test | not tried | not tried | not tried |

Everything else was tested in a PC simulator only. With an IHU 3.0 or 3.1, read [If a unit keeps restarting](#if-a-unit-keeps-restarting) before you install Homebrew.

| App | Version | IHU | Source and licence |
|---|---|---|---|
| Slint Showcase | 0.1.10-beta | 3.2 | [Source](https://github.com/AYastrebov/sensus-slint/tree/slint-showcase-0.1.10-beta/apps/slint-showcase), [GPL 3.0](LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/slint-showcase-0.1.10-beta/apps/slint-showcase/THIRD-PARTY.md) |
| Stopwatch | 0.1.6-beta | 3.2 | [Source](https://github.com/AYastrebov/sensus-slint/tree/stopwatch-0.1.6-beta/apps/stopwatch-tile), [MIT](https://github.com/AYastrebov/sensus-slint/blob/stopwatch-0.1.6-beta/apps/stopwatch-tile/LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/stopwatch-0.1.6-beta/apps/stopwatch-tile/THIRD-PARTY.md) |
| Files | 0.1.6-beta | 3.2 | [Tagged source](source/files-0.1.6-beta.bundle) · [Changes](source/files-0.1.6-beta.patch) · [MIT](https://github.com/AYastrebov/sensus-slint/blob/files-0.1.0-beta/apps/files/LICENSE) · [Third-party licences](source/files-0.1.6-beta-licences.md) |
| NES Player | 0.1.1-beta | 3.2 | [Source](https://github.com/AYastrebov/sensus-slint/tree/nes-0.1.1-beta/apps/nes), [GPL 2.0](https://github.com/AYastrebov/sensus-slint/blob/nes-0.1.1-beta/apps/nes/LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/nes-0.1.1-beta/apps/nes/THIRD-PARTY.md) |
| DIM Test | 0.1.0-beta | 3.2, with the 12.3-inch driver display | [Source](https://github.com/AYastrebov/sensus-slint/tree/dim-test-0.1.0-beta/apps/dim-test), [MIT](https://github.com/AYastrebov/sensus-slint/blob/dim-test-0.1.0-beta/apps/dim-test/LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/dim-test-0.1.0-beta/apps/dim-test/THIRD-PARTY.md) |

The Files update in this fork includes [its own source tag](#building-files). All other versions come from **[sensus-slint](https://github.com/AYastrebov/sensus-slint)**, under the tag with its number, also of those that Homebrew can go back to:
Showcase [0.1.9](https://github.com/AYastrebov/sensus-slint/tree/slint-showcase-0.1.9-beta/apps/slint-showcase) and [0.1.8](https://github.com/AYastrebov/sensus-slint/tree/slint-showcase-0.1.8-beta/apps/slint-showcase),
Stopwatch [0.1.5](https://github.com/AYastrebov/sensus-slint/tree/stopwatch-0.1.5-beta/apps/stopwatch-tile) and [0.1.4](https://github.com/AYastrebov/sensus-slint/tree/stopwatch-0.1.4-beta/apps/stopwatch-tile),
Files [0.1.5](source/files-0.1.5-beta.bundle), [0.1.4](source/files-0.1.4-beta.bundle), [0.1.3](source/files-0.1.3-beta.bundle), [0.1.2](source/files-0.1.2-beta.bundle), [0.1.1](source/files-0.1.1-beta.bundle) and [0.1.0](https://github.com/AYastrebov/sensus-slint/tree/files-0.1.0-beta/apps/files),
NES Player [0.1.0](https://github.com/AYastrebov/sensus-slint/tree/nes-0.1.0-beta/apps/nes). That of Showcase 0.1.7 and Stopwatch 0.1.3 is
[in this repository's history](https://github.com/AYastrebov/sensus-apps/tree/529146b/source).

## Install

For Files 0.1.6-beta, open **Repositories** in Homebrew, refresh and select **Branch → files-replace** under `sakramentas/sensus-apps`. Alternatively add `sakramentas/sensus-apps@files-replace`. Then open **Apps → Files** and choose **Install** or **Update**.

## If a unit keeps restarting

Owners of an IHU 3.0 and 3.1 report endless restarts after installing **Homebrew 1.1.3 or older**. The likely cause on a 3.0 is a background program that the unit starts at every boot and
that crashes on that processor. Homebrew has [steps for such a unit](https://github.com/aaayd/SPAppstore/blob/main/docs/car-install.md#a-unit-that-keeps-restarting).
Homebrew 1.1.4 and later are made to prevent this. One owner of an **IHU 3.0** reported on 2026-12-26 that a current version installs and opens there; that is one car, shortly after the
installation. For the **IHU 3.1** there is no such report: do not install Homebrew there for these apps. **Never install 1.1.3 or older on either.** The apps here are listed for the IHU 3.2 only.

The apps here are made so that they do not add to it:

- They have no background program, which the unit would start at every boot. The tools that make the packages refuse one.
- They are built for the older processor of the 3.0 too, and tested on both in the simulator.
- If an app is set to **Start with car** in Homebrew and fails early three times in a row right after the unit's start, it does nothing during the unit's first five minutes. Opened later, it
  starts as always, and an update gets a new try. A USB stick then gets a log whose name ends in `-held.log`.

None of this has been tried in a car. If a unit restarts after you opened one of these apps: turn **Start with car** off, uninstall the app in Homebrew, and please
[report it](https://github.com/AYastrebov/sensus-apps/issues) with your IHU version and the logs.

## Slint Showcase

A demo of the [Slint](https://slint.dev) user interface toolkit, written in Rust. Use it while parked.

| Open tile | Controls | Gauges | Car |
|---|---|---|---|
| ![Open tile](images/showcase-tile.png) | ![Controls page](images/showcase-controls.png) | ![Gauges page](images/showcase-gauges.png) | ![Car page](images/showcase-car.png) |

It also has pages for animations, lists, themes and the drawing speed: [all pictures](https://github.com/AYastrebov/sensus-slint#screenshots).

All pictures are from the PC simulator, version 0.1.8-beta; the speed on the About page is the PC's.

**What the Car page does.** Nothing until you press a button. **Start** downloads one small file each from `raw.githubusercontent.com` and
`api.open-meteo.com`, over the car's connection. For that it opens the unit's firewall (TCP 443, UDP 53) for itself or, if the unit does not accept
that, for all programs, until the test of that site ends. **Show** asks the unit for the car's position. It is only shown: not sent, not saved, not in the log.
**Listen** hears from the car whether it drives; while it does, the other pages are locked, until you stop it or close the app.
**Read** shows whether the unit is set to day or night, and its language, which it gives as a number. On the Theme page, **Day and night like the car**
follows the unit from then on. Should the app end during that question, or twice in a row right after it, the switch is off at the next start.

The internet and the position are asked for the way the Weather app does it, which works in a car. The showcase's own calls, the driving state and the unit's settings have run in the simulator only:
a report helps, also when something fails.

## Stopwatch

Start, stop, laps and reset. It goes on counting while its tile is closed, and if the unit ends the app, the time and laps are there when it is opened again. After a restart of the unit it comes back stopped,
at the last time it saved.

| ![Open tile](images/stopwatch-tile.png) | ![Full screen](images/stopwatch-full.png) |
|---|---|
| The open tile, running | Full screen, with all laps |

## Files

**0.1.6-beta · IHU 3.2 · simulator only.** Use while parked. Tested with SMB clients on a PC. Connectivity on a physical IHU and compatibility with iPhone Files still need confirmation.

### Paste and replace

Keep a separate backup. Changing a system file can prevent startup. A backup helps only if you can still access the destination.

1. Give the new file the same name and extension as the existing file. On the unit, open **USB stick**, tap the circle beside the file and choose **Copy**.
2. Go back to **Places** and open the destination folder. For the Bright theme, open **Programs of the unit** (`\SD2`) → **APL** → **RES** → **Skins** → **Bright**. You can also reach it through **All folders**.
3. Tap **Copy here**. If the file exists, check the destination and both sizes. **Replace** installs the new file, **Keep both** creates a numbered copy, and **Cancel** leaves this file alone. Each conflict asks separately. A new name creates a new file without a prompt.
4. Wait for the result before removing the stick. To restore the original, repeat with the backup under the original name.

[Preview the confirmation in the simulator](images/files-replace.png)

Files can paste into ordinary local folders where the system permits it. A locked file or a write-protected volume can prevent the operation. Files keeps both copies for folders and same-folder duplicates. It never merges folders. **Move**, **Delete** and **New folder** remain available on USB and in **My files**. Network sharing remains limited to directory listings and metadata.

For a replacement, Files flushes a temporary `.ihupart` file and compares it byte for byte with the source. It rechecks the metadata, renames the old file to a free `.ihuold` name and moves the verified copy into place. If that second rename fails, it attempts to restore the original. If restoration or cleanup fails, it shows the original's recovery path. The two renames are separate operations. A power loss between them can leave the original under the temporary name.

### Browse the tree on iPhone

Connect the parked car and the iPhone to the same trusted Wi-Fi network. The phone must be able to reach the selected address on TCP port 445. This is a direct connection to the unit. No USB export, computer, cloud account or additional iPhone app is needed.

1. In **Files** on the unit, open **Places → Share tree**. Compare **IP range** with the IPv4 address under **Settings → Wi-Fi → ⓘ** on your iPhone. Use **Next IP** to pick a matching range, then **Start**. After changing networks tap **Refresh**.
2. Leave Files visible. On iPhone, open **Files → Browse → … → Connect to Server** and enter the address shown on the unit, including `smb://` and `/Sensus`. If the phone shows a list of shares, choose **Sensus**.
3. Choose **Registered User**. Enter `files` and the temporary password on the car display. Use only this password. Each start generates a new one.
4. Open folders to see their contents. Refresh or reopen a folder after changes. Tap **Stop sharing** on the unit to disconnect.

| Choose an address | Connect from Files |
|---|---|
| ![Select a local IP](images/files-share.png) | ![Sample connection screen with mock credentials](images/files-connect.png) |

The screenshots use simulated addresses and example credentials. Use the values on your own display.

**What the phone can see.** The server lists names, sizes and dates on demand. It excludes USB mounts, reparse points and names outside the supported CE path format. The client can hide some entries, including dot files. Opening, previewing or downloading file contents is disabled. For the actual bytes, use **Copy to USB** on the unit. The share cannot create, modify or remove anything.

**Privacy.** File names may reveal sensitive information. SMB 2.0.2/2.1 signs messages but does not encrypt this traffic. Use a network you control. Sharing is off at launch. Only the chosen private IPv4 address is bound. The first authenticated phone's IP is retained for the session. The session ends after ten minutes, five unsuccessful sign-ins, loss of the address, or when the app is hidden or closed. The app makes no outgoing connections and changes no firewall or system share settings.

**Network check.** A site can load on the car while the app sees only the internal link to another module. When the two Windows IP Helper queries offer no usable address, Files tries a local Winsock interface query if supported and permitted. **Winsock IP** is a candidate from that query. Confirm the phone is in the displayed **IP range** before starting. Never use the car's address from the router in place of the address shown by Files.

If you see **110002**, compare the [three diagnostic rows](images/files-network.png) on home Wi-Fi and on a hotspot. After switching networks, reopen **Share tree** or tap **Retry**. **Same unit IP** and **Unit IP changed** compare consecutive failed checks in the same app process when each reports one unambiguous non-private address. A matching address across different networks is consistent with a separate network module. It cannot identify the Wi-Fi network.

The example uses simulated addresses. The numbers next to **IPv4 table** and **Adapters** count address entries, which may overlap. Windows supplies the adapter type. **Ethernet** alone does not identify the car's upstream connection. **Shared space**, **Test range**, **Non-private** and **Link-local** are excluded from sharing. The number after the slash is the subnet prefix length. **Unavailable** means the optional query could not be used. When the car provides the hotspot, look for the phone under connected devices. Both hotspot directions require a local path to the head unit.

| Screen | What happened |
|---|---|
| Sharing is off (110002) | Files could not find a usable private IPv4 address. It has not tried port 445 yet. Check the masked rows and tap **Retry** after connecting. |
| 10013 or 10048 | The unit denied access to port 445 or the port was busy, respectively. |
| Ready to connect | The local port opened. If it stays here, check the IP range and whether the network allows devices to communicate. |
| Client detected | A local TCP connection reached Files. Sign-in has yet to complete. |
| Connected | A signed SMB session is active. |

Retry and Refresh only check addresses. Neither starts sharing. For support, report the stage, the reason and the masked rows on the error screen. Keep passwords, addresses and personal information out of screenshots.

[Apple's instructions for connecting to a file server](https://support.apple.com/guide/iphone/iphe9aff429a/ios)

### USB shortcuts

| Places | Select files and folders | Completed inventory |
|---|---|---|
| ![Tree to USB](images/files-places.png) | ![Copy to USB](images/files-usb.png) | ![System tree saved](images/files-inventory.png) |

- In **Places**, tap **Copy root** to copy the accessible file tree, including hidden files, mounted internal volumes and empty folders. Check the stick and tap **Copy here**. The new folder is called `Files-root`. [See the confirmation](images/files-root.png).
- To choose just a few volumes, tap the circles on the right in **Places** and press **Copy to USB**. Selecting **Apps** includes **My files**, so only the last of these two selections stays checked.
- Open a folder and press **Folder to USB** to copy that folder and everything below it. For individual items use the circles on the left, then **Copy to USB**. After the first selection, **All** selects the level. **Shown** selects only the displayed rows when a list exceeds 5,000 entries. **Folder to USB** and **Copy root** have no row limit.
- For an inventory without file contents, tap **Tree to USB**. It saves `Files-tree.jsonl` at the top of the stick. You can also use **Copy to USB** from a file preview.

Use a private stick and keep the car parked. A root copy may include personal data and take a long time. With several sticks, tap **Next USB** to choose one. The shortcuts keep the originals and number duplicate names. They do not copy USB mounts, device namespaces or reparse points. The app counts skipped entries such as inaccessible files, paths too long for the destination and files that change size during the read. The unit stays live during the copy.

Files checks the minimum space needed when free space is available. Filesystem overhead can still fill the stick. If you tap **Stop** or a write fails, completed files remain on the stick. An interrupted root copy keeps the `Files-root.partial` name. A power loss can leave a temporary `.ihupart` file. Wait for the result before unplugging.

For other destinations use **Copy** and **Copy here**. Ordinary copies reserve 200 MiB on the volume that holds **My files**. Uninstalling Files may delete **My files**.

### Reading the inventory

Each UTF-8 line is a JSON object. The `root` record identifies the format. Each `file` or `folder` includes a full path, depth, name, byte size, attribute mask, individual flags, CE object ID and available creation, access and modification times in UTC and raw FILETIME ticks. Files include their extension. Unavailable dates are null.

Each `subtree` record totals that folder's descendants. Read the last `summary` record for totals, skipped USB drives, errors and `complete`. An `error` record gives the path and code when the unit denies access or a directory path exceeds the CE search limit. Other folders are still scanned. The inventory has no 5,000-entry display limit. Ordinary logs contain no file names or contents.

### Building Files

The [Git bundle](source/files-0.1.6-beta.bundle) contains the `files-0.1.6-beta` tag, build inputs and simulator. [Review the patch](source/files-0.1.6-beta.patch) against [0.1.5-beta](source/files-0.1.5-beta.bundle). The previous package remains available in Homebrew.

On Linux with clang, lld, LLVM, make, zip, rustup, Python 3 and uv, run these commands from this repository. The simulator needs a graphical session or Xvfb.

```sh
git clone -b files-0.1.6-beta source/files-0.1.6-beta.bundle files-build
cd files-build
make -C OpenIHU/sdk libs
make -C apps/files test
make -C apps/files test-share
make -C apps/files dist
```

## NES Player

Plays games for the Nintendo Entertainment System from a USB stick. **No car has run it yet, and it has no games in it**: put `.nes` files that you may use on the stick, at its top or in folders.

- **Copy** puts a game on the unit's hard disk, **Copy all** every one: then you need the stick no more. **Remove** deletes only that copy.
- **Only while parked.** A game waits as soon as the unit says that the car drives. If the unit does not say, the app asks you each time, and cannot stop a game by itself.
- It takes the car's music output during a game, so the radio stops until you pause.
- Nothing is saved yet: a game begins anew each time. No gamepads.

| ![The games](images/nes-list.png) | ![A game](images/nes-game.png) |
|---|---|
| The games on the unit and on a stick | A game, with its pad |

The game shown is [Thwaite](https://github.com/pinobatch/thwaite-nes) by Damian Yerrick (GPL 3.0 or later); it is not part of the app. Not affiliated with Nintendo.
[More about it, and what its log tells](https://github.com/AYastrebov/sensus-slint/tree/nes-0.1.1-beta/apps/nes#readme).

## DIM Test

Tries whether an ordinary app can draw on the 12.3-inch driver display: a moving pattern, for ten seconds, after you press **Start**. **No car has run it yet.** Only for people who want to help find out.

- **Only while parked.** The navigation's map goes away from the driver display while it runs, and may stay away, or a picture may freeze there, until the unit restarts.
- In the car's settings, under My Car, Displays, choose the navigation for the driver display first.
- It does nothing before **Start**, and goes no further if the unit does not have the display layer it expects.

| ![Open tile](images/dim-test-tile.png) | ![The pattern](images/dim-test-pattern.png) |
|---|---|
| The open tile | What should be on the driver display |

[What it does, and how to read its log](https://github.com/AYastrebov/sensus-slint/tree/dim-test-0.1.0-beta/apps/dim-test#readme).

## If you try one in a car

Please [say how it went](../../issues), with your IHU version. The apps write a log: with a USB stick plugged in while the app is open, it
is on the stick as `SlintShowcase.log`, `Stopwatch.log`, `Files.log`, `NESPlayer.log` or `DimTest.log`, and the log of the run before, which tells about a crash, as `...-before.log`.

From Showcase 0.1.10, Stopwatch 0.1.6, Files 0.1.0, NES Player 0.1.0 and DIM Test 0.1.0 on, the logs of the last ten runs are also on the unit, in `\HDD3\homebrew\logs`, the folder that Homebrew's own apps use. Other apps can read them there, and
RemoteLogger sends them to your server if you have set it up. If the app fails, the log says where. It never holds the car's position; the Showcase's does name the test sites and the unit's language number. Those of Files and NES Player never name a file.

## Make your own app

**[sensus-slint](https://github.com/AYastrebov/sensus-slint)** has all that these apps are made with: components, a simulator, a script that starts a new app, and a skill for coding agents.

## What is here

| | |
|---|---|
| `spappstore.json`, `packages/` | what Homebrew reads; written by [`repo-tool.py`](https://github.com/aaayd/SPAppstore-SampleRepo) |
| `images/` | the pictures above |
| `AGENTS.md` | rules for working on this repository, for agents and people |

Not affiliated with Volvo or SixtyFPS.
