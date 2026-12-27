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
| Files | 0.1.8-beta | 3.2 | [Tagged source](source/files-0.1.8-beta.bundle) · [Changes](source/files-0.1.8-beta.patch) · [MIT](https://github.com/AYastrebov/sensus-slint/blob/files-0.1.0-beta/apps/files/LICENSE) · [Third-party licences](source/files-0.1.8-beta-licences.md) |
| NES Player | 0.1.1-beta | 3.2 | [Source](https://github.com/AYastrebov/sensus-slint/tree/nes-0.1.1-beta/apps/nes), [GPL 2.0](https://github.com/AYastrebov/sensus-slint/blob/nes-0.1.1-beta/apps/nes/LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/nes-0.1.1-beta/apps/nes/THIRD-PARTY.md) |
| DIM Test | 0.1.0-beta | 3.2, with the 12.3-inch driver display | [Source](https://github.com/AYastrebov/sensus-slint/tree/dim-test-0.1.0-beta/apps/dim-test), [MIT](https://github.com/AYastrebov/sensus-slint/blob/dim-test-0.1.0-beta/apps/dim-test/LICENSE), with [other people's parts](https://github.com/AYastrebov/sensus-slint/blob/dim-test-0.1.0-beta/apps/dim-test/THIRD-PARTY.md) |

The Files update in this fork includes [its own source tag](#building-files). All other versions come from **[sensus-slint](https://github.com/AYastrebov/sensus-slint)**, under the tag with its number, also of those that Homebrew can go back to:
Showcase [0.1.9](https://github.com/AYastrebov/sensus-slint/tree/slint-showcase-0.1.9-beta/apps/slint-showcase) and [0.1.8](https://github.com/AYastrebov/sensus-slint/tree/slint-showcase-0.1.8-beta/apps/slint-showcase),
Stopwatch [0.1.5](https://github.com/AYastrebov/sensus-slint/tree/stopwatch-0.1.5-beta/apps/stopwatch-tile) and [0.1.4](https://github.com/AYastrebov/sensus-slint/tree/stopwatch-0.1.4-beta/apps/stopwatch-tile),
Files [0.1.7](source/files-0.1.7-beta.bundle), [0.1.6](source/files-0.1.6-beta.bundle), [0.1.5](source/files-0.1.5-beta.bundle), [0.1.4](source/files-0.1.4-beta.bundle), [0.1.3](source/files-0.1.3-beta.bundle), [0.1.2](source/files-0.1.2-beta.bundle), [0.1.1](source/files-0.1.1-beta.bundle) and [0.1.0](https://github.com/AYastrebov/sensus-slint/tree/files-0.1.0-beta/apps/files),
NES Player [0.1.0](https://github.com/AYastrebov/sensus-slint/tree/nes-0.1.0-beta/apps/nes). That of Showcase 0.1.7 and Stopwatch 0.1.3 is
[in this repository's history](https://github.com/AYastrebov/sensus-apps/tree/529146b/source).

## Install

In Homebrew: **Repositories**, **Add repository**, type `sakramentas/sensus-apps`, **Add** and choose the `files-themes` branch for Files 0.1.8-beta. Then **Apps**, choose one, **Install**.

For an update: **Repositories**, the refresh arrow, then **Update** next to the app. When there is a `beta` branch, the **Branch** button under the repository switches to it: it has versions that
nobody has tried in a car yet.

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

**0.1.8-beta · version code 9 · IHU 3.2 · simulator only.** The ARM package has been tested with a mobile-sized Chromium window and SMB clients on a PC. Physical IHU connectivity, wired CarPlay and Safari or Files on iOS still require a car test.

### Install or restore a theme

Use Files **0.1.8-beta** on the `files-themes` branch. This feature has only run in the simulator and in desktop tests. A theme replaces complete resource files on the head unit. Keep a separate copy of the originals off the unit. **If startup fails, Files may be inaccessible.** Use only your own or trusted themes, verify legibility and leave warning graphics intact. The format checks integrity but does not authenticate the author.

1. Export a `.sntheme` from Sensus Studio. Copy it to a writable USB stick with free space for an uncompressed backup. The internal volumes also need room for staged copies.
2. While parked, open **USB stick** and tap the filename. Check the groups and file count and tap **Install theme**. Keep power stable and the stick inserted until Files reports the result.
3. Files checks the current files, writes and verifies a numbered backup such as `Sensus-Backup-0001.sntheme` in the same USB folder, then prepares and checks the replacements. It preserves previous backups. To undo, open that backup and tap **Restore theme**. This makes another backup of the current files.
4. If the current files differ from the expected base, restore the most recent matching backup before switching themes. After an interrupted installation, open a theme again and choose **Recover** if prompted. Recovery uses local records and can only run if Files still opens. Keep any `.sn-old` files and backups if recovery fails.

| Review the theme | Find the backup |
|---|---|
| ![Install theme](images/files-theme-install.png) | ![USB backup](images/files-theme-backup.png) |

The package contains fixed resource IDs. Files resolves them locally to `\SD2\APL\RES\image.iarc`, three navigation symbol files under `\SD2\APL\RES\Navi\DIM_TBT\IMAGE` and thirteen map graphics under `\SD\Navi\GMP`. Only included files are touched. Files checks sizes, layout fingerprints, SHA-256 digests, USB origin and free space. It also recognizes the specific FM trial variant for a factory-based theme. Shared folders have no installation command. This version does not install fonts, instrument firmware or layouts.

### Manual file replacement

The separate **Copy → Copy here → Replace** flow from `files-replace` remains available for single files. It does not create a theme backup. Keep your own copy first. [View the replacement prompt](images/files-replace.png).

### Browse on iPhone

**0.1.8-beta** is visible under **Places → Share tree**. Use the unit while parked. Keep Files open, use your own phone and connect only on a network you trust. Neither HTTP nor SMB encrypts this traffic. Names and file contents can contain private data.

| On the unit | On the iPhone | Access |
|---|---|---|
| **Places → Share tree → Safari** | Safari | Browse the unit's tree, names, sizes and dates |
| Open a folder on the unit, then **Safari** | Safari | Browse and download files from this folder and its subfolders |
| **My files → Safari** and turn **Inbox on** | Safari | Also send new files to **My files → Inbox** |
| **Places → Share tree → Files (SMB)** | Files → Browse → … → Connect to Server | Browse the unit's tree, names, sizes and dates |

| Choose a service | Confirm a folder | Enter the address and PIN |
|---|---|---|
| ![Share tree](images/files-share-menu.png) | ![Folder and IP range](images/files-web-folder.png) | ![Safari sign-in with simulated values](images/files-web.png) |

#### Safari

1. Choose a row above. On a trusted LAN check that the phone's IPv4 address is in **IP range**. Use **Next IP** to change adapters and **Refresh** to recheck. If there is no LAN address, see the cable instructions below.
2. Check the folder shown under **Share**. Sharing a folder enables downloads of readable files including hidden files. At **My files**, uploads are optional and off by default. Tap **Start**.
3. Enter the exact address displayed on the unit in Safari, including **http://** and **:8080**. Use the eight-digit PIN shown in Files. The examples above are simulated. Keep your PIN private.
4. The browser page is in Portuguese. Open a folder, tap a file to download it or use **Filtrar esta página** to filter the current page. Pages contain up to 60 entries. **Enviar para My files › Inbox** appears only if you enabled it on the unit. Choose a file and tap **Enviar**.
5. Wait for transfers to finish. Tap **Stop sharing** on the unit. The session expires after 15 minutes including transfers. Start a fresh session for a new PIN if you close the browser or lose the cookie.

A PIN pairs one browser session. The temporary cookie is required for every file request. The unit accepts no remote deletes, renames or replacements. The Inbox accepts up to 64 new files and 512 MiB in total per session, subject to available space and the unit's 200 MiB reserve. Started uploads count against these limits. Failed transfers are discarded. Power loss can leave an unfinished .ihupart file. Keep the original until you have checked the copy.

#### iPhone Files (SMB)

Choose **Files (SMB)**, check the IP range and tap **Start**. On iPhone, choose **Connect to Server** and enter the displayed address including **smb://** and **/Sensus**. Use **Registered User**, username **files** and the temporary password shown on the unit. The SMB2 server signs messages and only serves metadata. It runs for up to ten minutes on a LAN or two minutes in the USB test.

| Choose an address | Sign in to SMB |
|---|---|
| ![Select a local IP](images/files-share.png) | ![Example connection](images/files-connect.png) |

[Apple's instructions for connecting to a file server](https://support.apple.com/guide/iphone/iphe9aff429a/ios)

#### When the unit sees only an internal link

A website may work on the unit even when the car's connectivity module handles the household Wi-Fi address. **Test range** alone does not provide a phone-facing IP. Changing protocols cannot make that address reachable. Files never starts a listener on that internal link or changes firewall rules. Both hotspot directions require a reachable address on the unit.

**Experimental wired CarPlay**

1. Connect your own iPhone directly to the CarPlay USB port. If Files recognizes a separate USB network adapter it can immediately offer **USB test**. Otherwise unplug the phone and any wireless adapter and tap **Retry**. Look for [the cable prompt](images/files-usb-check.png).
2. When prompted, reconnect the iPhone directly, start CarPlay and return to Files. Tap **Retry** within two minutes. An extra link must appear alongside the same internal address.
3. Tap [USB test](images/files-usb-link.png), check the requested access and confirm **Start USB**. Keep the cable connected. Use the displayed Safari or SMB address and credentials. iOS may limit access on this link. Files cannot verify the attached device.

Files starts no server until you confirm. It checks the selected link again before binding and throughout sharing. Only one service runs at a time. The first successful sign-in locks access to that peer address. Leaving the app, losing the link or failing five sign-ins stops the server. USB drives, reparse points and unsupported names are excluded. A network share never starts automatically on return to the app.

| Screen | What it means |
|---|---|
| [Sharing is off](images/files-network.png) (110002) | No usable LAN address. The app has not tried to open a port yet. **Same unit IP** compares consecutive checks of the unit's non-private address. |
| 110007 or 110008 | The cable check changed or expired, or the folder cannot be shared, respectively. |
| 10013 or 10048 | The selected port was denied or busy. Safari uses TCP 8080 and SMB uses TCP 445. |
| TCP 0 · HTTP 0 | The listener is open. No accepted client connection yet. Check the phone's route to this address. |
| TCP above zero · HTTP 0 | A connection arrived without a valid HTTP request. Check the exact address including http://. |
| Enter PIN in Safari | An HTTP request reached the server. Sign in on the phone. |
| [Safari paired](images/files-web-paired.png) or Connected | The browser paired or a signed SMB session is active. |

For support, send the version, stage and counters. Hide the address, PIN, password and personal file names.

### USB shortcuts

| Places | Select files and folders | Completed inventory |
|---|---|---|
| ![Tree to USB](images/files-places.png) | ![Copy to USB](images/files-usb.png) | ![System tree saved](images/files-inventory.png) |

- In **Places**, tap **Copy root** to copy the accessible file tree, including hidden files, mounted internal volumes and empty folders. Check the stick and tap **Copy here**. The new folder is called `Files-root`. [See the confirmation](images/files-root.png).
- To choose just a few volumes, tap the circles on the right in **Places** and press **Copy to USB**. Selecting **Apps** includes **My files**, so only the last of these two selections stays checked.
- Open a folder and press **Folder to USB** (**To USB** in the compact My files view) to copy that folder and everything below it. For individual items use the circles on the left, then **Copy to USB**. After the first selection, **All** selects the level. **Shown** selects only the displayed rows when a list exceeds 5,000 entries. **Folder to USB** and **Copy root** have no row limit.
- For an inventory without file contents, tap **Tree to USB**. It saves `Files-tree.jsonl` at the top of the stick. You can also use **Copy to USB** from a file preview.

Use a private stick and keep the car parked. A root copy may include personal data and take a long time. With several sticks, tap **Next USB** to choose one. The shortcuts keep the originals and number duplicate names. They do not copy USB mounts, device namespaces or reparse points. The app counts skipped entries such as inaccessible files, paths too long for the destination and files that change size during the read. The unit stays live during the copy.

Files checks the minimum space needed when free space is available. Filesystem overhead can still fill the stick. If you tap **Stop** or a write fails, completed files remain on the stick. An interrupted root copy keeps the `Files-root.partial` name. A power loss can leave a temporary `.ihupart` file. Wait for the result before unplugging.

For other destinations use **Copy** and **Copy here**. Changes on the unit are limited to **My files**, the app’s own folder. Uninstalling Files may delete that folder.

### Reading the inventory

Each UTF-8 line is a JSON object. The `root` record identifies the format. Each `file` or `folder` includes a full path, depth, name, byte size, attribute mask, individual flags, CE object ID and available creation, access and modification times in UTC and raw FILETIME ticks. Files include their extension. Unavailable dates are null.

Each `subtree` record totals that folder's descendants. Read the last `summary` record for totals, skipped USB drives, errors and `complete`. An `error` record gives the path and code when the unit denies access or a directory path exceeds the CE search limit. Other folders are still scanned. The inventory has no 5,000-entry display limit. Ordinary logs contain no file names or contents.

### Building Files

The [Git bundle](source/files-0.1.8-beta.bundle) contains the `files-0.1.8-beta` tag, build inputs and simulator. [Review the patch](source/files-0.1.8-beta.patch) against [0.1.7-beta](source/files-0.1.7-beta.bundle). The previous package remains available in Homebrew.

On Linux with clang, lld, LLVM, make, zip, rustup, Python 3 and uv, run these commands from this repository. The simulator needs a graphical session or Xvfb.

```sh
git clone -b files-0.1.8-beta source/files-0.1.8-beta.bundle files-build
cd files-build
make -C OpenIHU/sdk libs
make -C apps/files test
make -C apps/files test-themes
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
