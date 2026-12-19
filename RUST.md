# Fortnite Chaos (Rust version)

The same Fortnite Chaos as `fortnite_chaos_LAUNCHER.bat`, as one program: `fortnite_chaos.exe`. It has the same
effects, overlay, test panel, BetterTok live events, chat commands, 1v1 battles, lights and Stream Companion, and it
uses the same `config.json`. It doesn't need Python to run, and it's lighter on your PC (about 32 MB of memory
instead of about 160 MB).

Use one version or the other, never both at once: they share the same ports, so the second one just says "another
copy of Fortnite Chaos is already running".

## Setup

No GitHub account needed.

1. Click **Code > Download ZIP** on this page. Unzip it somewhere you'll keep it.
2. Open **Releases** on the right of this page, then the newest one. Under **Assets**, download `fortnite_chaos.exe`.
   Put it in the unzipped folder, next to `config.example.json`.
3. Make your `config.json`, one of these two ways:
   - **Easiest:** double-click `SETUP.bat`. It installs Python just for this setup window, then saves your choices
     (apps Start Stream opens, clip and report folders, BetterTok key). You won't need Python after that.
   - **Without Python:** copy `config.example.json`, rename the copy to `config.json`, and fill it in with Notepad.
     Anything left as `INSERT_...` counts as not set. See **config.json** in `README.md` for what each setting does.
4. Double-click `fortnite_chaos.exe`. Windows may say "Windows protected your PC" the first time, because the program
   isn't signed: click **More info**, then **Run anyway**. Leave its window open while you stream.
5. The first time, Windows asks whether to let `fortnite_chaos.exe` through the firewall: allow it on private
   networks, so the test panel works on your tablet or phone. Only devices on your home network can reach it.
6. In TikTok LIVE Studio, add a **Link** source: `http://127.0.0.1:8766/overlay.html`
7. Connect your gifts, one of these two ways (the same as the Python version, see `README.md`):
   - **BetterTok Creator plan (easiest):** put your BetterTok Developer API key in `config.json`
     (`bettertok_api_key`), then restart. The window says `BetterTok: connected to your live events`.
   - **Any gift tool (BetterTok, TikFinity):** make each gift trigger a webhook, like `http://127.0.0.1:8766/invert`.
     `http://127.0.0.1:8766/random` picks a random effect and `http://127.0.0.1:8766/wheel` spins the mystery wheel.

To try every effect without sending gifts, open `http://127.0.0.1:8766/panel.html` while it's running. On a tablet
or phone on the same Wi-Fi, use the address the window prints at start (like `http://192.168.1.20:8766/panel.html`).

**F8 is the panic key:** it turns everything off.

## Stream Companion

The test panel's **Companion** button opens it (chat, today's viewers, stream health, dead-chat coach). To try it on
its own without Fortnite Chaos, run `fortnite_chaos.exe --companion` and open `http://127.0.0.1:8767/`.

## Jumpscare clips

Pictures and sounds go in `assets` exactly as `README.md` says. For video jumpscares (clips with sound), install
ffmpeg so `ffmpeg` and `ffprobe` work in a terminal, for example:

```
winget install Gyan.FFmpeg
```

## Updates

When `fortnite_chaos.exe` opens, it checks for a newer version. If there is one, it asks before installing. It
updates the folder the same way the Python version does (your `config.json`, Discord token and own pictures and
sounds are kept, replaced files are saved in `Old versions`), then swaps in the new `fortnite_chaos.exe` and opens it.

## Going back to the Python version

Close `fortnite_chaos.exe`, then double-click `fortnite_chaos_LAUNCHER.bat`. `Start Stream.bat` and `Stream Doctor.bat`
open `fortnite_chaos.exe` whenever it's in this folder, so move it out to have them open the Python one. Both use the same `config.json` and the
same viewer files, so nothing is lost either way.
