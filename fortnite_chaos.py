"""
Fortnite Chaos (Windows, keyboard + mouse, no extra installs)

TikFinity gift -> "Trigger Webhook" -> one of the URLs below -> chaos for a while.
Every URL is http://127.0.0.1:8766/<name>

Control and aim effects last a random 20-30s each time, /spin 20s, /blind and /fog 10-15s (see SECONDS below).

CONTROLS (these stack: a new one adds to whatever is already running, e.g. /invert + /rotate combine)
  /invert         W<->S and A<->D swapped
  /rotate         W->A, A->S, S->D, D->W
  /jumpswap       Space<->Ctrl (jump <-> crouch)
  /noscope        right-click blocked (can't aim)
  /invertmouse    mouse up is down
  /sensitivity    mouse 3x faster or 3x slower (random)

AIM + MAP (stack with the controls above; /lookdown and /lookup replace each other)
  /lookdown       aim pinned to the floor - you can't look up
  /lookup         aim pinned to the sky - you can't look down
  /spin           nonstop 360s                               (20s)
  /mapspam        keeps opening and closing the map

ONE-OFFS
  /emote          forces a random emote, movement frozen for 3s

SCREEN EFFECTS (on your screen AND on stream - stack with the controls above)
  /blind          black screen except a small circle
  /fog            white haze that fades out
  /jumpscare      full-screen picture + sound                (1.5s)
  /fakeban        fake "account banned" screen               (6s)
  /bsod           fake Windows blue screen                   (6s)
  /blink          your eyelids keep closing                  (20s)
  /lowhp          pulsing red screen edges + heartbeat       (20s)
  /creeper        creeper hisses, explodes, leaves a hole in your screen   (10s hole)
  /dvd            DVD-style logo bounces round the screen, new colour off every wall   (20s)
                  (hidden on your screen while LIVE Studio or a browser is in front, so it doesn't double up on the overlay)
  /flashbang      white flash, no sound                      (5s)
                  Works like the BetterTok flashbang.py, built in: every gift restarts the flash,
                  it covers your main monitor only, http://127.0.0.1:8765/trigger and Ctrl+Alt+F trigger it,
                  and its own browser source http://localhost:8765/ still flashes + rings for viewers.
                  (don't run flashbang.py at the same time)
  Viewers see them through a Link source in LIVE Studio: http://127.0.0.1:8766/overlay.html
  Put jumpscare.png (and jumpscare.wav) next to this script, in "assets" or in "Tiktok Jumpscare" - the Discord
  jumpscare bot's jumpscare.wav in there is used automatically.

SPECIALS
  /random         RANDOM CHAOS: picks any effect above, /chaos or /wheel
  /wheel          spins a wheel on the overlay (3s), then fires what it lands on
  /chaos          CHAOS MODE: two control effects at once
  /off            turns everything off
  /party          smart-light party only, no screen effect (20s, or ?seconds=) - e.g. for a new superfan
  /status         what's running
  /menu           shows or hides the gift menu on the overlay (also ?show=1 or ?show=0)
  /topsender      shows the top senders on the overlay right now

  add ?seconds=30 to any URL to set the length, e.g. /invert?seconds=30
  add ?user=NAME&gift=GIFT to show who sent it in the on-screen popup, e.g.
      /invert?user=%nickname%&gift=%giftName%   (see TikFinity placeholder notes)

KEYBOARD TRIGGERS (for tools that press keys, like BetterTok's "Simulate Keystrokes"):
  F5 invert | F6 rotate | F7 jumpswap | F9 emote | F10 random
  F11 noscope
  (these keys are swallowed while the script runs so they don't reach Fortnite)

TEST PANEL: open http://127.0.0.1:8766/panel.html in a browser for a button per effect.
            On a tablet or phone on the same Wi-Fi, use the PC's address instead (the window prints it at start,
            like http://192.168.1.20:8766/panel.html). The first time, allow Python through Windows Firewall.
ON-STREAM TIMER: the overlay shows which effect is running and how long is left.
  Add ?timer=bottom to the overlay link to put it at the bottom, or ?timer=off to hide it.
ON-STREAM BANNER: the overlay also shows the "who sent what" banner (moves to the top with ?timer=bottom).
COMBO METER: every gift fills the overlay's bar. COMBO_GOAL gifts inside COMBO_WINDOW seconds fires /chaos.
CHAT VOTES: send chat messages to /chat (?user=NAME&text=MESSAGE, or a JSON body with the comment). Every
  vote_every_minutes (config.json, default 15) chat gets 30s to vote. Rounds swap between 1-4 and 5-8, and the
  winner is drawn by share of the votes. Votes only start once chat messages are arriving. /vote starts one now.
GIFT STRENGTH: config.json "gift_power": {"Rose": 1, "Galaxy": 3} makes a gift's effects last that many times longer.
GIFT MENU: shows itself on the overlay for 12s every menu_every_minutes (config.json, default 5; 0 turns it off).
CRASHES: if Fortnite Chaos crashes it restarts itself in the same window (it gives up after 5 crashes in 2 minutes).
TOP SENDERS: every 5-10 minutes the overlay shows who sent the most effects this stream.
The wheel, combo meter, top senders and gift menu are on the overlay only, so they don't cover your own screen.

PANIC KEY: F8 instantly restores your normal keys and mouse, and clears screen effects.

TABBED OUT: keys and mouse only get messed with while a game is the window in front. Alt-tab away and they
  work normally, so you can type and use the desktop (effect timers keep counting, screen effects still show).

OTHER GAMES: config.json "games" lists the games that get the effects, by the name in Task Manager's Details tab
  (".exe" optional), plus "fullscreen" for any game that fills the screen:
      "games": ["FortniteClient-Win64-Shipping", "VALORANT-Win64-Shipping", "fullscreen"]
  Left out, it's Fortnite and any full-screen game. The keys are WASD, Space and Ctrl and the map is M in every
  game. The forced emote needs Fortnite's emote wheel, so random picks and votes leave it out in other games.

GIFT LOG: every gift and effect is saved to Stream Reports\\events-<date>.csv for Stream Report and Chaos Clips.

SMART LIGHTS: with the Tuya Lights Stream Deck plugin running, effects also play on the room lights
  (flashbang: lights out, then a slow fade back; low HP: red heartbeat; DVD: the logo's colour; creeper:
  green hiss, white boom, smoking embers; and more). A Stream Deck key set to "Chaos light effects on / off"
  turns them off mid-stream. config.json "lights_url": "" turns it off here.

DISCORD JUMPSCARE (replaces the old Node.js bot.js - no Node needed any more):
  "!jumpscare" in your Discord channel fires /jumpscare, max 3 per person per day.
  The bot token and channel are read from config.json (or "Tiktok Jumpscare\\discord_token.txt", or the old bot.js).
  Uses (and keeps) the same jumpscare-state.json, so reset-jumpscare.bat still resets everyone's limit.

Run:  py -3 fortnite_chaos.py     (leave the window open while streaming)
"""
import base64
import csv
import ctypes
import ctypes.wintypes as wt
import hashlib
import ipaddress
import json
import math
import os
import queue
import random
import re
import socket
import ssl
import struct
import subprocess
import sys
import threading
import time
import traceback
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, unquote, urlencode, urlparse

import stream_config

# ---------------- settings ----------------
PORT = 8766
# How long effects last, in seconds. (low, high) picks a random whole number of seconds in that range
# each time; a single number is a fixed length. Anything not listed uses DEFAULT_SECONDS.
DEFAULT_SECONDS = (20, 30)
SECONDS = {"jumpscare": 1.5, "flashbang": 5.2,  # short on purpose
           "blind": (10, 15), "fog": (10, 15), "spin": 20,
           "fakeban": 6, "bsod": 6, "blink": 20, "lowhp": 20, "creeper": 11.5,  # creeper = fuse + hole
           "dvd": 20}
MAX_STACK_SECONDS = 90  # repeat gifts add time, but an effect never stacks past this much time left
PANIC_SCAN = 0x42  # F8
# Key triggers (scan codes): F5, F6, F7, F9, F10, F11.
# Change these if Fortnite or another app uses them.
HOTKEYS = {0x3F: "invert", 0x40: "rotate", 0x41: "jumpswap", 0x43: "emote", 0x44: "random",
           0x57: "noscope"}
POPUP_SECONDS = 5  # how long the "who triggered what" banner stays on screen
EFFECT_NAMES = {
    "invert": "Inverted movement",
    "rotate": "Rotated movement",
    "jumpswap": "Jump / crouch swapped",
    "noscope": "No-scope mode (can't aim)",
    "invertmouse": "Inverted mouse",
    "sensitivity": "Sensitivity roulette",
    "emote": "Forced emote",
    "lookdown": "Look at the floor",
    "lookup": "Look at the sky",
    "spin": "360 spin",
    "mapspam": "Map spam",
    "blind": "Blinded",
    "fog": "Fog",
    "jumpscare": "JUMPSCARE",
    "flashbang": "Flashbang",
    "fakeban": "Fake ban",
    "bsod": "Fake blue screen",
    "blink": "Blinking eyes",
    "lowhp": "Low HP",
    "creeper": "Creeper hole",
    "dvd": "DVD bounce",
}
# Short names for the mystery wheel and the gift menu
SHORT_NAMES = {
    "invert": "Inverted", "rotate": "Rotated", "jumpswap": "Jump swap", "noscope": "No-scope",
    "invertmouse": "Invert mouse", "sensitivity": "Sensitivity", "emote": "Emote", "lookdown": "Look down",
    "lookup": "Look up", "spin": "360 spin", "mapspam": "Map spam", "blind": "Blind", "fog": "Fog",
    "jumpscare": "Jumpscare", "flashbang": "Flashbang", "fakeban": "Fake ban", "bsod": "Blue screen",
    "blink": "Blink", "lowhp": "Low HP", "creeper": "Creeper", "dvd": "DVD bounce",
}
# Your Fortnite binds, as scan codes (layout independent)
W, A, S, D = 0x11, 0x1E, 0x1F, 0x20
SPACE, LCTRL = 0x39, 0x1D
EMOTE, MAP = 0x30, 0x32  # B, M

# Forced emote: taps B to open the emote wheel, flicks the mouse towards a random slot
# and clicks it. Every key and mouse button is frozen for EMOTE_LOCK_SECONDS so you can't cancel it -
# you can only look around.
EMOTE_WHEEL_SLOTS = 6     # slots on the wheel (first one straight up, going clockwise)
EMOTE_FLICK = 300         # how far to flick the mouse; raise it if it doesn't pick a slot
EMOTE_WHEEL_DELAY = 0.25  # wait for the wheel to open before flicking
EMOTE_LOCK_SECONDS = 3

# Mouse amounts depend on your in-game sensitivity - tune these after a test.
SPIN_COUNTS = 3000        # mouse movement for one full 360; raise it if the spin falls short
SPIN_TURN_SECONDS = 1.0   # how long each 360 of /spin takes
LOOK_PUSH = 40            # mouse movement every 10ms pinning your aim down/up; raise it if you can still look away
SENSITIVITY_CHOICES = (3.0, 1 / 3)
MAPSPAM_GAP = 0.6

BLIND_HOLE = 0.18         # size of the hole in /blind, as a fraction of the screen height

FLASHBANG_PORT = 8765     # the old flashbang.py's port, so existing TikFinity links keep working
FLASH_HOLD = 1.2          # seconds of full white
FLASH_FADE = 4.0          # fade out time
FLASH_VOLUME = 0.5        # 0.0 - 1.0 (it's loud, start low!)
JUMPSCARE_VOLUME = 1.15   # jumpscare sound boost (1.0 = as recorded); a limiter stops it distorting. Needs ffmpeg.
FLASH_HOTKEY_SCAN = 0x21  # F, pressed together with Ctrl+Alt

WHEEL_SPIN = 2.2          # mystery wheel: seconds spinning (the effect fires when it stops)
WHEEL_HOLD = 0.8          # seconds it stays up showing the result
COMBO_GOAL = 10           # gifts needed to fire /chaos
COMBO_WINDOW = 60         # ...within this many seconds
VOTE_EVERY_MINUTES = 15     # chat votes on an effect this often (config.json "vote_every_minutes" overrides it)
TOP_SENDER_EVERY = (300, 600)  # show the top senders every 5-10 minutes
TOP_SENDER_SECONDS = 8    # for this long
MENU_SHOW_SECONDS = 12    # the gift menu shows itself for this long, every menu_every_minutes (config.json)
VOTE_SECONDS = 30         # how long chat gets to vote
VOTE_OPTIONS = 4
VOTE_RESULT_SECONDS = 4   # the winner stays up this long
CHAT_ALIVE_SECONDS = 300  # votes only start if a chat message arrived within this long
NAMED_EFFECTS = {"fakeban", "bsod", "creeper", "jumpscare"}  # these show the gifter's name inside the effect
RESTART_CODE, ALREADY_RUNNING = 3, 2  # exit codes the crash restarter understands
TOP_SENDER_COUNT = 3      # how many names
NOT_A_GIFT = {"", "test panel"}  # never listed as a top sender (lower case)
FAKE_BAN_TITLE = "YOU HAVE BEEN BANNED"
FAKE_BAN_TEXT = ("Your account has been permanently banned for cheating,\n"
                 "exploits, or receiving too many gifts from viewers.\n"
                 "We recommend not streaming Fortnite ever again.")
OVERLAY_PUSH_GAP = 0.05    # seconds between overlay updates while something is changing
CREEPER_FUSE = 1.5        # seconds of hissing face before the explosion
CREEPER_BLAST = 0.15      # seconds of white when it blows
CREEPER_HOLE = 0.36       # hole size, as a fraction of the screen height
BLINK_CYCLE = 3.5         # one blink every this many seconds
LOWHP_BEAT = 0.9          # seconds per heartbeat; matches heartbeat.mp3
LOWHP_SOUND_LENGTH = 8.6  # heartbeat.mp3 restarts after this long
# Which gift picture (assets\\gifts) shows next to which effect in the gift menu. Set in config.json,
# e.g. "gift_icons": {"random": "003_Heart_Me.png"}
GIFT_ICONS = stream_config.get("gift_icons", {})
# ------------------------------------------

# Each group in the order the gift menu and test panel list it
CONTROL_LIST = ["invert", "rotate", "jumpswap", "noscope", "invertmouse", "sensitivity"]
MOVE_LIST = ["lookdown", "lookup", "spin", "mapspam"]
SCREEN_LIST = ["blind", "fog", "jumpscare", "flashbang", "fakeban", "bsod", "blink", "lowhp", "creeper", "dvd"]
CONTROL = set(CONTROL_LIST)
SCREEN = set(SCREEN_LIST)
SILENT = {"jumpscare", "flashbang", "fakeban", "bsod"}  # no banner while they run (it would spoil them)
CREDIT_AFTER = {"fakeban", "bsod"}  # the banner naming the sender comes when these end
TIMED_SCREEN = {"blink", "lowhp", "creeper", "dvd"}  # screen effects that show a timer on the overlay
MOVES = set(MOVE_LIST)  # timed, but stack with controls instead of replacing them
INSTANT = {"emote"}  # one-offs that don't replace anything
RANDOM_POOL = CONTROL | SCREEN | MOVES | INSTANT
# Chaos Mode only combines effects from different groups, so they never fight over the same keys
GROUPS = [{"invert", "rotate"}, {"jumpswap"}, {"noscope"}, {"invertmouse", "sensitivity"}]
MOVE_KEYS = (W, A, S, D, SPACE)
MOUSE_HOOK_EFFECTS = {"noscope"}  # need the low-level mouse hook
RAW_MOUSE_EFFECTS = {"invertmouse", "sensitivity"}         # need to read raw mouse movement

MAGIC = 0x46434B59  # marks input we inject ourselves so we never remap it
LLKHF_EXTENDED = 0x01
LLKHF_INJECTED = 0x10
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_SCANCODE = 0x0008
MOUSEEVENTF_MOVE, MOUSEEVENTF_LEFTDOWN, MOUSEEVENTF_LEFTUP = 0x0001, 0x0002, 0x0004
WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONDOWN, WM_RBUTTONUP = 0x0201, 0x0202, 0x0204, 0x0205
WM_MOUSEWHEEL, WM_INPUT = 0x020A, 0x00FF
WM_APP_MOUSEHOOK = 0x8001  # tells the hook thread which mouse hooks to have on
WM_APP_REHOOK = 0x8002     # tells the hook thread to put hooks back (wParam: 1 = keyboard, 2 = mouse)
WM_APP_DROPHOOK = 0x8003   # test only (/hooks/test): drops the keyboard hook the way Windows does
WM_MOUSEMOVE = 0x0200
PROBE = 0x46434B50   # marks the watchdog's test key / mouse nudge, which our hooks swallow
PROBE_VK = 0xE8      # an unassigned key, so a test key that slips past a dead hook does nothing
HOOK_CHECK_SECONDS = 3  # how often the watchdog checks the hooks while a game is in front

ULONG_PTR = ctypes.c_size_t


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("vkCode", wt.DWORD), ("scanCode", wt.DWORD), ("flags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("pt", wt.POINT), ("mouseData", wt.DWORD), ("flags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD),
                ("dwFlags", wt.DWORD), ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class _INPUTUNION(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("u", _INPUTUNION)]


class RAWINPUTDEVICE(ctypes.Structure):
    _fields_ = [("usUsagePage", wt.USHORT), ("usUsage", wt.USHORT), ("dwFlags", wt.DWORD), ("hwndTarget", wt.HWND)]


class RAWINPUTHEADER(ctypes.Structure):
    _fields_ = [("dwType", wt.DWORD), ("dwSize", wt.DWORD), ("hDevice", wt.HANDLE), ("wParam", wt.WPARAM)]


class RAWMOUSE(ctypes.Structure):
    _fields_ = [("usFlags", wt.USHORT), ("ulButtons", wt.ULONG), ("ulRawButtons", wt.ULONG),
                ("lLastX", wt.LONG), ("lLastY", wt.LONG), ("ulExtraInformation", wt.ULONG)]


class RAWINPUT(ctypes.Structure):
    _fields_ = [("header", RAWINPUTHEADER), ("mouse", RAWMOUSE)]


user32 = ctypes.windll.user32 if os.name == "nt" else None


def _send_key_input(vk, scan, flags, extra=MAGIC):
    inp = INPUT(type=1, u=_INPUTUNION(ki=KEYBDINPUT(vk, scan, flags, 0, extra)))
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def send_key(scan, up):
    _send_key_input(0, scan, KEYEVENTF_SCANCODE | (KEYEVENTF_KEYUP if up else 0))


def send_mouse(flags, dx=0, dy=0, extra=MAGIC):
    inp = INPUT(type=0, u=_INPUTUNION(mi=MOUSEINPUT(dx, dy, 0, flags, 0, extra)))
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def mask_alt():
    """Taps an unused key. When we swallow the F of Ctrl+Alt+F, the game would otherwise see Alt
    pressed and released on its own, which opens the window menu and freezes your movement."""
    for flags in (0, KEYEVENTF_KEYUP):
        _send_key_input(0xE8, 0, flags)


def tap_key(scan, hold=0.05):
    send_key(scan, False)
    time.sleep(hold)
    send_key(scan, True)


# ---------------- is a game the window in front? ----------------
# Effects only happen while a game is the window in front. config.json "games" says which: the names Task
# Manager's Details tab shows for them (".exe" optional, e.g. "VALORANT-Win64-Shipping"), plus "fullscreen"
# for any app that fills the screen. Left out, it's Fortnite and any full-screen game.
FORTNITE = "fortniteclient-win64-shipping"  # lower case, start of the .exe name
DEFAULT_GAMES = [FORTNITE, "fullscreen"]
FORTNITE_ONLY = {"emote"}  # needs Fortnite's emote wheel, so it's left out of random picks in other games
# Apps that can show the overlay itself (LIVE Studio, browsers). While one is in front, the DVD logo on your
# screen hides, so it doesn't bounce on top of the overlay's own logo. Lower case .exe names.
OVERLAY_VIEWERS = {"tiktok live studio.exe", "brave.exe", "chrome.exe", "msedge.exe", "firefox.exe", "opera.exe"}
# Never a game, even full screen (the desktop, the Start menu, stream apps, video players)
NEVER_GAMES = OVERLAY_VIEWERS | {
    "explorer.exe", "searchhost.exe", "startmenuexperiencehost.exe", "shellexperiencehost.exe", "lockapp.exe",
    "textinputhost.exe", "applicationframehost.exe", "taskmgr.exe", "discord.exe", "spotify.exe", "obs64.exe",
    "bettertok-desktop.exe", "streamer.bot.exe", "vlc.exe", "mpc-hc64.exe", "python.exe", "pythonw.exe", "py.exe",
    "cmd.exe", "windowsterminal.exe", "powershell.exe", "code.exe", "claude.exe",
    "mstsc.exe", "msrdc.exe", "vmconnect.exe", "vmware.exe", "vmware-vmx.exe", "virtualboxvm.exe", "parsecd.exe",
    "powerpnt.exe", "winword.exe", "excel.exe", "microsoft.media.player.exe", "wmplayer.exe", "mpv.exe",
    "potplayermini64.exe", "steam.exe", "steamwebhelper.exe", "epicgameslauncher.exe", "slack.exe", "ms-teams.exe",
    "notion.exe", "obsidian.exe", "photos.exe", "zoom.exe"}
DESKTOP_CLASSES = {"Progman", "WorkerW", "Shell_TrayWnd"}


def _game_names(value):
    """config.json "games" (a list, or names split by commas) as lower-case names without ".exe".
    An empty list means no games (keys and mouse are never changed); only a missing or broken setting
    falls back to the default."""
    if isinstance(value, str):
        value = value.split(",")
    if not isinstance(value, list):
        value = DEFAULT_GAMES
    names = [str(v).strip().lower() for v in value if str(v).strip()]
    return [n[:-4] if n.endswith(".exe") else n for n in names]


GAMES = _game_names(stream_config.get("games", DEFAULT_GAMES))
ANY_FULLSCREEN = "fullscreen" in GAMES
GAMES = [g for g in GAMES if g != "fullscreen"]
# fortnite: the game in front (or the last one) is Fortnite, so Fortnite-only effects can come up
focus = {"game": False, "viewer": False, "fortnite": any(g.startswith(FORTNITE) for g in GAMES) or ANY_FULLSCREEN,
         "name": "", "front": ""}  # viewer: one of OVERLAY_VIEWERS is in front. name: the game in front, for the log
# front: the app in front right now (its .exe name), so the log can say what took you out of the game
_u32 = ctypes.WinDLL("user32") if os.name == "nt" else None  # own copy, so its argtypes can't upset other calls


class MONITORINFO(ctypes.Structure):
    _fields_ = [("cbSize", wt.DWORD), ("rcMonitor", wt.RECT), ("rcWork", wt.RECT), ("dwFlags", wt.DWORD)]


def _window_class(hwnd):
    cls = ctypes.create_unicode_buffer(64)
    user32.GetClassNameW(hwnd, cls, 64)
    return cls.value


def _fills_screen(hwnd):
    """True if the window covers its monitor (a full-screen or borderless game). A maximized app doesn't count:
    with an auto-hiding taskbar it covers the whole monitor too, which would make Word or Notepad a "game".
    Apps keep a title bar or a resize border (WS_CAPTION / WS_THICKFRAME) even when they draw their own title
    bar, as Electron apps do, so a maximized window with either is an app. A maximized window with neither is a
    borderless game, whether it's a popup or a plain window. Custom-frame apps without a resize border are in
    NEVER_GAMES."""
    _u32.IsZoomed.argtypes = [wt.HWND]
    _u32.GetWindowLongW.argtypes = [wt.HWND, ctypes.c_int]
    style = _u32.GetWindowLongW(hwnd, -16) & 0xFFFFFFFF  # GWL_STYLE
    framed = style & 0x00C00000 == 0x00C00000 or style & 0x00040000  # WS_CAPTION, WS_THICKFRAME
    if framed and _u32.IsZoomed(hwnd):
        return False
    _u32.GetWindowRect.argtypes = [wt.HWND, ctypes.POINTER(wt.RECT)]
    _u32.MonitorFromWindow.argtypes = [wt.HWND, wt.DWORD]
    _u32.MonitorFromWindow.restype = wt.HANDLE
    _u32.GetMonitorInfoW.argtypes = [wt.HANDLE, ctypes.POINTER(MONITORINFO)]
    r, mi = wt.RECT(), MONITORINFO(cbSize=ctypes.sizeof(MONITORINFO))
    mon = _u32.MonitorFromWindow(hwnd, 2)  # MONITOR_DEFAULTTONEAREST
    if not (_u32.GetWindowRect(hwnd, ctypes.byref(r)) and mon and _u32.GetMonitorInfoW(mon, ctypes.byref(mi))):
        return False
    m = mi.rcMonitor
    # within 2px: display scaling can round the window and the monitor differently. A maximized window
    # hangs about 8px past every edge, so it still doesn't match.
    return all(abs(a - b) <= 2 for a, b in ((r.left, m.left), (r.top, m.top), (r.right, m.right), (r.bottom, m.bottom)))


def _is_game(hwnd, exe):
    """Does this window get the effects? exe is its lower-case .exe name, "" if Windows wouldn't say."""
    name = exe[:-4] if exe.endswith(".exe") else exe
    if name and any(name.startswith(g) for g in GAMES):
        return True
    return ANY_FULLSCREEN and exe not in NEVER_GAMES and _window_class(hwnd) not in DESKTOP_CLASSES \
        and _fills_screen(hwnd)


def _process_path(k32, h):
    """The .exe path of an open process handle, or None."""
    buf, size = ctypes.create_unicode_buffer(520), wt.DWORD(520)
    return buf.value if k32.QueryFullProcessImageNameW(wt.HANDLE(h), 0, buf, ctypes.byref(size)) else None


class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [("dwSize", wt.DWORD), ("cntUsage", wt.DWORD), ("th32ProcessID", wt.DWORD),
                ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", wt.DWORD), ("cntThreads", wt.DWORD),
                ("th32ParentProcessID", wt.DWORD), ("pcPriClassBase", ctypes.c_long), ("dwFlags", wt.DWORD),
                ("szExeFile", ctypes.c_wchar * 260)]


def _exe_by_pid(pid):
    """A process's .exe name from Windows' process list, which works even when an anti-cheat won't let us
    open the process itself. Lower case, "" if not found."""
    k32 = ctypes.WinDLL("kernel32")
    k32.CreateToolhelp32Snapshot.restype = wt.HANDLE
    k32.Process32FirstW.argtypes = k32.Process32NextW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
    snap = k32.CreateToolhelp32Snapshot(0x2, 0)  # TH32CS_SNAPPROCESS
    if not snap or snap == wt.HANDLE(-1).value:
        return ""
    try:
        e = PROCESSENTRY32W(dwSize=ctypes.sizeof(PROCESSENTRY32W))
        ok = k32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            if e.th32ProcessID == pid:
                return e.szExeFile.lower()
            ok = k32.Process32NextW(snap, ctypes.byref(e))
        return ""
    finally:
        k32.CloseHandle(wt.HANDLE(snap))


def _game_by_window(hwnd):
    """For when Windows won't say which app a window is: Fortnite's own window by its look (an Unreal window
    called Fortnite) counts as Fortnite. Anything else is "" (unknown)."""
    title = ctypes.create_unicode_buffer(64)
    user32.GetWindowTextW(hwnd, title, 64)
    return FORTNITE + ".exe" if _window_class(hwnd) == "UnrealWindow" and title.value.startswith("Fortnite") else ""


def _foreground_exe(hwnd):
    """That window's .exe name in lower case ("" if unknown), or None if it's one of ours
    (our banners must never count as tabbing out)."""
    pid = wt.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    if pid.value == os.getpid():
        return None
    k32 = ctypes.windll.kernel32
    k32.OpenProcess.restype = wt.HANDLE
    h = k32.OpenProcess(0x1000, False, pid.value)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return _exe_by_pid(pid.value) or _game_by_window(hwnd)
    try:
        return os.path.basename(_process_path(k32, h) or "").lower()
    finally:
        k32.CloseHandle(wt.HANDLE(h))


def effect_pool():
    """The effects random picks, the wheel and chat votes choose from, for the game being played."""
    return RANDOM_POOL if focus["fortnite"] else RANDOM_POOL - FORTNITE_ONLY


def focus_watcher():
    """Looks the window up when the front window changes (and once a second while "fullscreen" is on, as a
    game can go full screen after it opens), so this costs next to nothing."""
    user32.GetForegroundWindow.restype = wt.HWND
    user32.GetWindowThreadProcessId.argtypes = [wt.HWND, ctypes.POINTER(wt.DWORD)]
    last, checked = None, 0.0
    while True:
        time.sleep(0.1)
        try:
            hwnd = user32.GetForegroundWindow()
            if not hwnd:  # no window in front happens for a moment during alt-tab
                continue
            now = time.time()
            if hwnd == last and not (ANY_FULLSCREEN and now - checked >= 1):
                continue
            exe = _foreground_exe(hwnd)
            if exe is None:
                last = hwnd
                continue
            # Couldn't tell what it is (anti-cheat can refuse for a moment while a game starts): look again
            # next time round, instead of treating it as "not a game" until you next alt-tab.
            last, checked = (hwnd if exe else None), now
            focus["front"] = exe or _window_class(hwnd) or "an unknown app"
            focus["viewer"] = exe in OVERLAY_VIEWERS
            is_game = _is_game(hwnd, exe)
            if is_game:
                focus["fortnite"] = exe.startswith(FORTNITE)
                focus["name"] = "Fortnite" if focus["fortnite"] else (exe[:-4] if exe.endswith(".exe") else exe) \
                    or "the game"
            if is_game == focus["game"]:
                continue
            focus["game"] = is_game
            with lock:
                running = bool(active)
                if is_game:
                    _resync_held()  # keys held while tabbing back in follow the running remaps
            if running:
                log(f"{time.strftime('%H:%M:%S')} - " + (f"back in {focus['name']}, effects on" if is_game
                                                         else f"tabbed out to {focus['front']}, keys and mouse back to normal"))
        except Exception:
            traceback.print_exc()


# ---------------- gift log ----------------
_event_lock = threading.Lock()


def log_event(who, gift, effect, seconds, mystery):
    """One line per gift/effect in Stream Reports\\events-<date>.csv. Never gets in the way of the effect."""
    now = time.time()
    path = os.path.join(APP_LOG_DIR, time.strftime("events-%Y-%m-%d.csv", time.localtime(now)))
    try:
        with _event_lock:
            os.makedirs(APP_LOG_DIR, exist_ok=True)
            new = not os.path.exists(path)
            with open(path, "a", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["time", "who", "gift", "effect", "seconds", "mystery"])
                w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now)), who, gift, effect,
                            f"{seconds:.1f}", int(mystery)])
    except OSError:
        pass  # e.g. the file is open in Excel - skip this one


# ---------------- effects ----------------
def _pairs(*p):
    m = {}
    for a, b in p:
        m[a] = b
        m[b] = a
    return m


def _length(name):
    """How many seconds this effect should run for this time."""
    s = SECONDS.get(name, DEFAULT_SECONDS)
    return random.randint(*s) if isinstance(s, tuple) else s


# What each effect does while it runs. Effects that act elsewhere (mouse hook, raw mouse,
# their own thread or the screen) just return an empty dict.
EFFECTS = dict.fromkeys(CONTROL | MOVES | SCREEN, dict)
EFFECTS.update({
    "invert": lambda: {"map": _pairs((W, S), (A, D))},
    "rotate": lambda: {"map": {W: A, A: S, S: D, D: W}},
    "jumpswap": lambda: {"map": _pairs((SPACE, LCTRL))},
    "sensitivity": lambda: {"factor": random.choice(SENSITIVITY_CHOICES)},
    "spin": lambda: {"dir": random.choice((-1, 1))},
    "dvd": lambda: {"x0": random.random(), "y0": random.random()},  # where on its bounce path it starts
})

# ---------------- state ----------------
lock = threading.RLock()
active = {}   # effect name -> end time
data = {}     # effect name -> what EFFECTS[name]() returned
totals = {}   # effect name -> its full length in seconds (for the on-stream timer)
keymap = {}   # merged key remaps of the running effects
blocked = set()  # keys whose presses are ignored right now
hotkeys_down = set()  # trigger keys currently held (so key-repeat doesn't re-trigger)
held = {}       # physical key -> key we are sending in its place, while it is held down
passthru = set()  # keys that must behave normally until physically released
pressed = set()   # keys physically held right now (real presses only, not ones we or other apps send)
move_lock = {"until": 0.0}  # keys and mouse buttons frozen until this time (forced emote)
flash = {"count": 0, "ring": None, "creeper": None}  # flashbangs so far (the 8765 browser source watches it) + .wav paths
rbutton = {"blocked": False}  # right-click down was swallowed, so swallow its release too
hook_thread_id = {"id": 0}
hook_seen = {"kb": 0.0, "mouse": 0.0}  # when each hook last swallowed the watchdog's test event
hook_info = {"mouse_on": False, "rehooks": 0, "last_rehook": 0.0}  # kept up to date by the hook thread
emote_busy = threading.Lock()

# ---------------- smart lights ----------------
# Effects also play on the Tuya bulbs through the Tuya Lights Stream Deck plugin's local API (flashbang = lights
# out then a slow fade back, low HP = red heartbeat, DVD = the logo's colour, and so on). config.json
# "lights_url": "" turns it off. If the plugin isn't running nothing happens, it just checks again later.
LIGHTS_URL = (stream_config.get("lights_url", "http://127.0.0.1:8790") or "").rstrip("/")
PARTY_SECONDS = 20  # /party (superfan light party) length when the link has no ?seconds=
LIGHTS_RETRY = 30  # seconds to wait before trying again after the plugin didn't answer
_lights_q = queue.Queue()


def lights(action, **params):
    """Tell the lights plugin about an effect (never blocks: a worker thread sends it)."""
    if LIGHTS_URL:
        _lights_q.put((action, params))


def _lights_extra(name):
    """Extra details some light effects need to stay in step with the screen. Call with the lock held."""
    d = data.get(name) or {}
    if name == "dvd":
        return {"x0": round(d.get("x0", 0), 4), "y0": round(d.get("y0", 0), 4)}
    if name == "spin":
        return {"dir": d.get("dir", 1)}
    return {}


def _lights_worker():
    # No proxy lookup: plain urlopen checks the Windows proxy settings on every call (up to ~30ms spikes).
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    down_until = 0.0
    while True:
        action, params = _lights_q.get()
        if time.time() < down_until and action == "start":
            continue
        try:
            opener.open(f"{LIGHTS_URL}/fx/{action}?{urlencode(params)}", timeout=0.5).read()
            down_until = 0.0
        except Exception:
            down_until = time.time() + LIGHTS_RETRY
popups = queue.Queue()  # (headline, detail) messages for the on-screen banner
stream_banner = {"id": 0, "head": "", "detail": "", "icon": None, "until": 0.0}  # same banner, for viewers (overlay.html)
late_credit = {}  # effect -> (headline, detail, icon) to announce when it ends
wheel = {"id": 0, "names": [], "pick": 0, "until": 0.0}  # the mystery wheel on the overlay
combo = {"times": []}  # when the recent gifts came in
senders = {}  # sender name -> effects sent this stream
top_show = {"next": time.time() + random.uniform(*TOP_SENDER_EVERY), "until": 0.0}
menu = {"on": False}  # gift menu on the overlay
menu_show = {"next": 0.0, "until": 0.0}  # when the gift menu next shows itself
chat = {"last": 0.0}  # when the last chat message arrived
vote = {"id": 0, "options": [], "votes": {}, "until": 0.0, "winner": None, "show_until": 0.0, "next": 0.0,
        "first": 1 + VOTE_OPTIONS}  # number of the first option: rounds swap between 1-4 and 5-8
_logq = queue.Queue()


def log(msg):
    """Never blocks or crashes the caller, even if the console window is paused or closed."""
    _logq.put(msg)


def _log_writer():
    """Prints each line, and keeps a copy in Stream Reports\\chaos-log-<date>.txt so problems can be looked at later."""
    while True:
        msg = _logq.get()
        try:
            print(msg, flush=True)
        except Exception:
            pass
        try:
            path = os.path.join(APP_LOG_DIR, time.strftime("chaos-log-%Y-%m-%d.txt"))
            with open(path, "a", encoding="utf-8") as f:
                f.write(time.strftime("[%H:%M:%S] ") + str(msg) + "\n")
        except Exception:
            pass


def announce(headline, detail, icon=None):
    """Shows the banner on your screen AND on stream. (PC warnings use popups.put, so viewers don't see them.)"""
    popups.put((headline, detail))
    with lock:
        stream_banner.update(id=stream_banner["id"] + 1, head=headline, detail=detail, icon=icon,
                             until=time.time() + POPUP_SECONDS)


def _clean(text, limit=32):
    text = "".join(ch for ch in (text or "") if ch.isprintable()).strip()
    return text[:limit]


def _rebuild():
    """Recalculate the merged key remaps and blocked keys. Call with the lock held."""
    keymap.clear()
    blocked.clear()
    for name in active:  # oldest first: each new remap applies on top of the ones already running
        m = data[name].get("map", {})
        for k in set(keymap) | set(m):
            now_goes_to = keymap.get(k, k)
            keymap[k] = m.get(now_goes_to, now_goes_to)
        blocked.update(data[name].get("block", ()))
    for k in [k for k, v in keymap.items() if k == v]:  # two swaps can cancel out
        del keymap[k]
    _resync_held()


def _physically_down(sc):
    """True if Windows also has this key down. pressed alone could hold a key whose release the hook missed."""
    vk = user32.MapVirtualKeyW(sc, 1)  # MAPVK_VSC_TO_VK
    return bool(vk and user32.GetAsyncKeyState(vk) & 0x8000)


def _resync_held():
    """A key you're holding follows the new remaps straight away, so nothing sticks. Call with the lock held."""
    # Keys held since before this remap started (or since one ended) switch over now. Before, they only
    # switched on their next key-repeat, which pressed the new key without letting go of the old one: in
    # Fortnite you'd stand still, then keep walking after letting go, until something like opening the
    # inventory reset its keys.
    if focus["game"]:
        for sc in list(pressed):
            new = keymap.get(sc)
            if new and sc not in held and _physically_down(sc):
                send_key(sc, True)
                send_key(new, False)
                held[sc] = new
                passthru.discard(sc)
    for sc, dst in list(held.items()):
        new = keymap.get(sc)
        if new == dst:
            continue
        send_key(dst, True)
        if new:
            send_key(new, False)
            held[sc] = new
        else:
            send_key(sc, False)
            passthru.add(sc)
            del held[sc]


def _sync_mouse_hook():
    """Mouse hooks are only on while an effect needs them, so they can't add mouse lag otherwise."""
    with lock:
        buttons = MOUSE_HOOK_EFFECTS & set(active) or time.time() < move_lock["until"]
        want = (1 if buttons else 0) | (2 if RAW_MOUSE_EFFECTS & set(active) else 0)
    if hook_thread_id["id"]:
        user32.PostThreadMessageW(hook_thread_id["id"], WM_APP_MOUSEHOOK, want, 0)


def _start(name, end):
    """Turn an effect on. Call with the lock held."""
    data[name] = EFFECTS[name]()
    if name == "jumpscare":
        data[name]["img"] = _pick_jumpscare()
        data[name]["id"] = random.randrange(1 << 30)  # tells the overlay to start the clip again
        if data[name]["img"] in jumpscare_seconds:
            end = time.time() + jumpscare_seconds[data[name]["img"]]
    active[name] = end
    totals[name] = end - time.time()
    if name == "flashbang":
        flash["count"] += 1
    lights("start", name=name, seconds=round(end - time.time(), 2), **_lights_extra(name))
    if name in EFFECT_THREADS:
        threading.Thread(target=EFFECT_THREADS[name], daemon=True).start()


def _stop(name, why="replaced"):
    """Turn an effect off and undo anything it is holding. Call with the lock held."""
    if name in active:
        lights("stop", name=name, why=why)
    active.pop(name, None)
    data.pop(name, None)
    totals.pop(name, None)


def _stack(name, secs, now):
    """Add an effect on top of what's running. Call with the lock held, then _rebuild()."""
    if name in active and active[name] > now and name not in ("flashbang", "jumpscare"):  # these restart
        # same effect again: add time, up to the cap (a longer ?seconds= is never cut short)
        end = max(active[name], min(active[name] + secs, now + MAX_STACK_SECONDS))
        totals[name] += end - active[name]
        active[name] = end
        lights("start", name=name, seconds=round(end - now, 2))
    else:
        if name in ("lookdown", "lookup"):
            _stop("lookup" if name == "lookdown" else "lookdown")  # they'd just fight
        _start(name, now + secs)


# Random chaos and the wheel: every effect can come up, but the longer one hasn't, the more likely it gets.
# Weight = 1 + WAIT_BOOST for each pick it has missed, up to WAIT_CAP picks (so at most 2.5x as likely).
# Effects that haven't come up yet this stream start at the top. The last pick never comes straight back.
WAIT_BOOST = 0.15
WAIT_CAP = 10
_waits = {}  # draw name ("random", "wheel") -> {effect: picks since it last came up}
_last_pick = {}


def _weights(key, pool):
    waits = _waits.setdefault(key, {})
    return {e: 0.0 if e == _last_pick.get(key) and len(pool) > 1 else 1 + WAIT_BOOST * min(waits.get(e, WAIT_CAP), WAIT_CAP)
            for e in sorted(pool)}


def _draw(key, pool):
    """Next effect for this kind of draw, weighted towards the ones that haven't come up lately."""
    weights = _weights(key, pool)
    pick = random.choices(list(weights), weights=list(weights.values()))[0]
    waits = _waits[key]
    for e in pool:
        waits[e] = min(waits.get(e, WAIT_CAP) + 1, WAIT_CAP)
    waits[pick] = 0
    _last_pick[key] = pick
    return pick


def _spin_wheel(pick):
    """Start the overlay's wheel, landing on `pick`. False if it's already spinning for another gift."""
    with lock:
        now = time.time()
        if now < wheel["until"]:
            return False
        others = random.sample(sorted(effect_pool() - {pick}), 7)
        at = random.randrange(8)
        others.insert(at, pick)
        wheel.update(id=wheel["id"] + 1, names=[SHORT_NAMES[n] for n in others], pick=at,
                     until=now + WHEEL_SPIN + WHEEL_HOLD)
    lights("start", name="wheel", seconds=WHEEL_SPIN)
    return True


def start_vote():
    """Chat gets VOTE_SECONDS to vote. Rounds swap between 1-4 and 5-8, so messages left over from the last
    vote can't count in this one. Returns the options."""
    with lock:
        now = time.time()
        first = 1 + VOTE_OPTIONS if vote["first"] == 1 else 1
        vote.update(id=vote["id"] + 1, options=random.sample(sorted(effect_pool()), VOTE_OPTIONS), votes={}, first=first,
                    until=now + VOTE_SECONDS, winner=None, show_until=0.0,
                    next=now + max(1.0, _minutes("vote_every_minutes", VOTE_EVERY_MINUTES)) * 60)
        return list(vote["options"])


def add_chat(user, text):
    """A chat message. Returns the number it voted for (e.g. 1-4 or 5-8), or None."""
    with lock:
        chat["last"] = time.time()
        m = re.fullmatch(r"\s*#?\s*([1-9])\s*", text or "")
        if not m or time.time() >= vote["until"]:
            return None
        option = int(m.group(1)) - vote["first"] + 1  # 1 = the first option on screen
        if not 1 <= option <= len(vote["options"]):
            return None  # a number from the last round
        key = user or f"anon{len(vote['votes'])}"  # nameless messages each count once
        vote["votes"][key] = option  # changing your mind replaces your vote
        return int(m.group(1))


def _vote_counts():
    """Votes for each option so far. Call with the lock held."""
    counts = [0] * len(vote["options"])
    for choice in vote["votes"].values():
        counts[choice - 1] += 1
    return counts


def finish_vote():
    """Counts the votes and fires the winner. Returns the winning effect, or None if nobody voted."""
    with lock:
        counts = _vote_counts()
        vote["until"] = 0.0
        if not any(counts):
            vote["show_until"] = 0.0
            return None
        # proportional: an option with 30% of the votes has a 30% chance, so every vote counts
        vote["winner"] = random.choices(range(len(counts)), weights=counts)[0]
        vote["show_until"] = time.time() + VOTE_RESULT_SECONDS
        effect = vote["options"][vote["winner"]]
    activate(effect, None, "Chat vote", None, counted=False)
    return effect


def vote_loop():
    """Ends votes when time's up, and starts the next one if chat is talking."""
    # the first vote waits a full interval, instead of starting on the stream's first chat message
    vote["next"] = max(vote["next"], time.time() + _minutes("vote_every_minutes", VOTE_EVERY_MINUTES) * 60)
    while True:
        time.sleep(0.5)
        try:
            now = time.time()
            if vote["until"] and now >= vote["until"]:
                finish_vote()
            every = _minutes("vote_every_minutes", VOTE_EVERY_MINUTES)
            if (every and not vote["until"] and now >= vote["next"] and now - chat["last"] < CHAT_ALIVE_SECONDS):
                start_vote()
        except Exception:
            traceback.print_exc()


def _minutes(key, default):
    try:
        return max(0.0, float(stream_config.get(key, default)))
    except (TypeError, ValueError):
        return float(default)


def _gift_power(gift):
    """How many times longer this gift's effects last (config.json "gift_power"). 1 if it isn't listed."""
    powers = stream_config.get("gift_power", {})
    if not gift or not isinstance(powers, dict):
        return 1.0
    for name, power in powers.items():
        if _gift_key(str(name)) == _gift_key(gift):
            try:
                return min(10.0, max(0.1, float(power)))
            except (TypeError, ValueError):
                return 1.0
    return 1.0


def _powered(secs, power):
    """Gift strength makes an effect longer, but never past MAX_STACK_SECONDS (a longer ?seconds= is kept)."""
    return secs if power == 1 else min(secs * power, max(secs, MAX_STACK_SECONDS))


def _stop_code(who):
    code = re.sub(r"[^A-Z0-9]+", "_", (who or "").upper()).strip("_")[:20]
    return f"{code}_DID_THIS" if code else "TOO_MANY_GIFTS"


def _count_gift(who):
    """Feeds the combo meter and the top senders. True when this gift completes the combo."""
    with lock:
        now = time.time()
        if who and who.lower() not in NOT_A_GIFT:
            senders[who] = senders.get(who, 0) + 1
        combo["times"] = [t for t in combo["times"] if now - t < COMBO_WINDOW] + [now]
        if len(combo["times"]) < COMBO_GOAL:
            return False
        combo["times"] = []
    return True


def activate(name, secs=None, who=None, gift=None, mystery=False, counted=True):
    """Fire an effect. mystery: it came from the wheel. counted: False if this isn't a viewer's gift."""
    if counted and _count_gift(_clean(who)):
        threading.Timer(0.3, activate, ("chaos",), {"who": "GIFT COMBO", "counted": False}).start()
    if name == "random":  # any effect, Chaos Mode, or the wheel
        name, mystery = _draw("random", effect_pool() | {"chaos", "wheel"}), True
    if name == "wheel":
        name, mystery = _draw("wheel", effect_pool()), True
        if _spin_wheel(name):  # the effect waits for the wheel. If it's already spinning, this gift fires right away.
            threading.Timer(WHEEL_SPIN, activate, (name, secs, who, gift), {"mystery": True, "counted": False}).start()
            return name
    if name in FORTNITE_ONLY and not focus["fortnite"]:
        # needs Fortnite's emote wheel: in another game the gift gets a random effect instead of nothing
        name, mystery = _draw("random", effect_pool()), True
    if name not in EFFECTS and name not in INSTANT and name != "chaos":
        return None
    who, gift = _clean(who), _clean(gift)
    sender = who or "Someone"
    headline = f"{sender} sent {gift}" if gift else f"{sender} triggered an effect"
    icon = _gift_icon(gift)
    power = _gift_power(gift)

    now = time.time()
    left = None
    if name in INSTANT:
        threading.Thread(target=INSTANT_ACTIONS[name], daemon=True).start()
        lights("start", name=name, seconds=EMOTE_LOCK_SECONDS)
        label = EFFECT_NAMES[name]
        logged = name
    elif name == "chaos":
        secs = _powered(secs or _length("chaos"), power)
        pool = random.sample(GROUPS, 2)
        picks = [random.choice(sorted(g)) for g in pool]
        with lock:
            for n in picks:
                _stack(n, secs, now)
            _rebuild()
        lights("start", name="chaos", seconds=3)  # a rainbow strobe burst, then the picks' own light cues
        left = secs
        label = "CHAOS MODE: " + " + ".join(EFFECT_NAMES[n] for n in picks)
        logged = "chaos:" + "+".join(picks)
    else:
        secs = _powered(secs or _length(name), power)
        with lock:
            _stack(name, secs, now)
            if name in NAMED_EFFECTS:
                data[name]["who"] = who
            _rebuild()
            left = active[name] - now
        label = EFFECT_NAMES[name]
        logged = name
        if name == "sensitivity":
            label += " (3x faster)" if data[name]["factor"] > 1 else " (3x slower)"
    _sync_mouse_hook()
    label += " (random chaos)" if mystery else ""
    detail = label if left is None or name in SILENT else f"{label} - {left:.0f}s"
    if name in CREDIT_AFTER:
        with lock:
            late_credit[name] = (headline, detail, icon)
    elif name not in SILENT:  # jumpscare and flashbang are their own popup
        announce(headline, detail, icon)
    # Key and mouse effects only work while the game is in front. Say so, so a "nothing happened" is explainable.
    hands_on = name in CONTROL | MOVES or name == "chaos"  # (a forced emote logs its own "skipped" line)
    away = "" if focus["game"] or not hands_on else \
        f" [not in game: {focus['front'] or 'another app'} in front - starts when you click back into the game]"
    log(f"{time.strftime('%H:%M:%S')} - {headline}: {detail}{away}")
    log_event(who, gift, logged, EMOTE_LOCK_SECONDS if left is None else left, mystery)
    return name


def clear(why="timer", names=None):
    """Turn off the given effects (default: all of them)."""
    if names is None and why != "timer":
        lights("stop", name="party", why=why)  # panic/off also ends a superfan light party (not in `active`)
    with lock:
        if why != "timer":
            move_lock["until"] = 0.0
        names = [n for n in (names or list(active)) if n in active]
        if not names:
            return
        for n in names:
            _stop(n, why)
        _rebuild()
        credits = [late_credit.pop(n) for n in names if n in late_credit]
    _sync_mouse_hook()
    shown = [n for n in names if n not in SILENT]
    if why == "timer":
        for c in credits:
            announce(*c)
    if why != "closing" and shown:
        detail = "Panic key pressed" if why == "panic key" else \
            " + ".join(EFFECT_NAMES.get(n, n) for n in shown) + " ended"
        announce("Back to normal", detail)
    if shown:
        log(f"{time.strftime('%H:%M:%S')} - {', '.join(shown)} off ({why})")


def _ctrl_alt_held():
    return bool(user32.GetAsyncKeyState(0x11) & 0x8000 and user32.GetAsyncKeyState(0x12) & 0x8000)


def handle_key(sc, down, flags, extra):
    """Called for every keypress. Returns True if the key should be swallowed."""
    if extra == PROBE:  # the watchdog's test key: proves the hook is still on, and no app ever sees it
        hook_seen["kb"] = time.time()
        return True
    if extra == MAGIC:
        return False
    if sc == FLASH_HOTKEY_SCAN and (down and _ctrl_alt_held() or not down and sc in hotkeys_down):
        # Ctrl+Alt+F, the old flashbang hotkey (TikFinity "press key")
        if down and sc not in hotkeys_down:
            hotkeys_down.add(sc)
            mask_alt()
            threading.Thread(target=activate, args=("flashbang",), daemon=True).start()
        elif not down:
            hotkeys_down.discard(sc)
        return True
    if sc in HOTKEYS and not flags & LLKHF_EXTENDED:
        # works for real key presses AND for keys pressed by BetterTok/TikFinity
        if down and sc not in hotkeys_down:
            hotkeys_down.add(sc)
            threading.Thread(target=activate, args=(HOTKEYS[sc],), daemon=True).start()
        elif not down:
            hotkeys_down.discard(sc)
        return True
    if flags & (LLKHF_INJECTED | LLKHF_EXTENDED):
        return False
    if down and sc == PANIC_SCAN:
        threading.Thread(target=clear, args=("panic key",), daemon=True).start()
        return False
    with lock:
        if down:
            pressed.add(sc)
        else:
            pressed.discard(sc)
        game = focus["game"]  # tabbed out: new presses behave normally (releases below still undo held remaps)
        if down and game and time.time() < move_lock["until"]:
            return True  # frozen mid-emote (releases still go through)
        if down and game and sc in blocked:
            return True  # releases still go through, so nothing gets stuck
        if sc in passthru:
            if not down:
                passthru.discard(sc)
            return False
        if down:
            dst = held.get(sc) or (keymap.get(sc) if game else None)
            if dst:
                held[sc] = dst
        else:
            dst = held.pop(sc, None)
        if not dst:
            return False
        send_key(dst, not down)
    return True


def handle_mouse(msg, flags, extra):
    """Mouse buttons and wheel. Returns True if the event should be swallowed."""
    if extra == MAGIC or flags & 0x01:  # LLMHF_INJECTED
        return False
    with lock:
        game = focus["game"]  # tabbed out: mouse buttons behave normally
        frozen = game and time.time() < move_lock["until"]  # mid-emote: no buttons, no scrolling
        if msg == WM_MOUSEWHEEL:
            return frozen
        btn = "L" if msg in (WM_LBUTTONDOWN, WM_LBUTTONUP) else "R"
        down = msg in (WM_LBUTTONDOWN, WM_RBUTTONDOWN)
        if btn == "L":
            return down and frozen  # releases still go through, so nothing gets stuck
        # No-Scope (or mid-emote)
        if down:
            rbutton["blocked"] = (game and "noscope" in active) or frozen
            return rbutton["blocked"]
        blocked_r, rbutton["blocked"] = rbutton["blocked"], False
        return blocked_r  # only swallow the release if we swallowed the press


# Raw mouse: Fortnite reads raw mouse movement, so instead of blocking it we add a correction
# straight after each real movement (e.g. -2x for inverted, +2x for 3x faster).
_mouse_rest = [0.0, 0.0]


def handle_raw_move(dx, dy):
    if not focus["game"]:
        return
    with lock:
        fx = fy = 1.0
        if "sensitivity" in active:
            fx = fy = data["sensitivity"]["factor"]
        if "invertmouse" in active:
            fy = -fy
    cx = dx * (fx - 1) + _mouse_rest[0]
    cy = dy * (fy - 1) + _mouse_rest[1]
    ix, iy = int(cx), int(cy)
    _mouse_rest[0], _mouse_rest[1] = cx - ix, cy - iy
    if ix or iy:
        send_mouse(MOUSEEVENTF_MOVE, ix, iy)


# ---------------- effect threads ----------------
def force_emote():
    if not focus["game"] or not focus["fortnite"]:
        log(f"{time.strftime('%H:%M:%S')} - forced emote skipped, "
            + ("it only works in Fortnite" if focus["game"] else "no game is in front"))
        return
    if not emote_busy.acquire(blocking=False):
        return  # one is already playing
    try:
        with lock:
            move_lock["until"] = time.time() + EMOTE_LOCK_SECONDS
        _sync_mouse_hook()  # mouse buttons need the hook while frozen
        for sc in MOVE_KEYS:  # let go of anything you're holding so the emote isn't cancelled
            send_key(sc, True)
        tap_key(EMOTE)
        time.sleep(EMOTE_WHEEL_DELAY)
        if not focus["game"]:
            return  # tabbed out just now: don't flick and click on the desktop
        slot = random.randrange(EMOTE_WHEEL_SLOTS)
        angle = 2 * math.pi * slot / EMOTE_WHEEL_SLOTS  # 0 = straight up, clockwise
        dx, dy = round(math.sin(angle) * EMOTE_FLICK), round(-math.cos(angle) * EMOTE_FLICK)
        send_mouse(MOUSEEVENTF_MOVE, dx, dy)
        time.sleep(0.08)
        send_mouse(MOUSEEVENTF_LEFTDOWN)
        time.sleep(0.05)
        send_mouse(MOUSEEVENTF_LEFTUP)
        time.sleep(max(0.0, move_lock["until"] - time.time()) + 0.05)
    except Exception:
        traceback.print_exc()
    finally:
        emote_busy.release()
        _sync_mouse_hook()  # unfrozen: drop the hook again if nothing else needs it


INSTANT_ACTIONS = {"emote": force_emote}


def _running(name, started):
    with lock:
        return name in active and data.get(name) is started


def map_spam():
    """Keeps tapping M until it ends, then makes sure the map is closed."""
    with lock:
        me = data.get("mapspam")
    is_open = False
    while _running("mapspam", me):
        if focus["game"]:
            tap_key(MAP)
            is_open = not is_open
        time.sleep(MAPSPAM_GAP)
    if is_open and focus["game"]:
        tap_key(MAP)


def pin_aim(name, push):
    """Keeps shoving your aim to the floor (or sky) so you can't look away until it ends."""
    with lock:
        me = data.get(name)
    while _running(name, me):
        if focus["game"]:
            send_mouse(MOUSEEVENTF_MOVE, 0, push)
        time.sleep(0.01)


def spin():
    """Nonstop 360s until it ends."""
    with lock:
        me = data.get("spin")
    speed = me["dir"] * SPIN_COUNTS / SPIN_TURN_SECONDS  # mouse movement per second
    rest, last = 0.0, time.time()
    while _running("spin", me):
        time.sleep(0.01)
        now = time.time()
        rest += speed * (now - last)
        last = now
        ix = int(rest)
        rest -= ix
        if ix and focus["game"]:
            send_mouse(MOUSEEVENTF_MOVE, ix, 0)


EFFECT_THREADS = {"spin": spin, "mapspam": map_spam,
                  "lookdown": lambda: pin_aim("lookdown", LOOK_PUSH),
                  "lookup": lambda: pin_aim("lookup", -LOOK_PUSH)}


# ---------------- hook watchdog ----------------
# Windows quietly removes a keyboard or mouse hook that takes too long to answer (about a second), with no error.
# Then key swaps, the Ctrl+Alt+F flashbang hotkey and no-scope stop working while the banner, log and lights carry on as normal.
# So while a game is in front, a test key (and a zero-distance mouse nudge while the mouse hook is on) goes out
# (1px and back) every few seconds. Our hooks swallow them, so no app sees them. If one goes missing twice in a row, the hook
# thread puts that hook back. Only while a game is in front: test keys could stop the PC going to sleep.
_hook_missed = {"kb": 0, "mouse": 0}


def check_hooks(strikes=2):
    """Sends the test events and puts back any hook that missed `strikes` checks in a row.
    Returns {"kb": True/False, "mouse": True/False (only while the mouse hook is on)}."""
    tid = hook_thread_id["id"]
    if not tid:
        return {}
    mouse = hook_info["mouse_on"]
    sent = time.time()
    _send_key_input(PROBE_VK, 0, KEYEVENTF_KEYUP, PROBE)
    if mouse:  # 1px and straight back: Windows drops a 0px move before the hook. Both are swallowed; past a
        send_mouse(MOUSEEVENTF_MOVE, 1, 0, PROBE)  # dead hook they still add up to no movement
        send_mouse(MOUSEEVENTF_MOVE, -1, 0, PROBE)
    time.sleep(1.0)
    result, redo = {}, 0
    for kind, bit, on in (("kb", 1, True), ("mouse", 2, mouse)):
        if not on:
            _hook_missed[kind] = 0
            continue
        result[kind] = ok = hook_seen[kind] >= sent
        _hook_missed[kind] = 0 if ok else _hook_missed[kind] + 1
        if _hook_missed[kind] >= strikes:
            _hook_missed[kind] = 0
            redo |= bit
    if redo:
        user32.PostThreadMessageW(tid, WM_APP_REHOOK, redo, 0)
    return result


def hook_watchdog():
    while True:
        time.sleep(HOOK_CHECK_SECONDS)
        try:
            if focus["game"]:
                check_hooks()
            else:
                _hook_missed.update(kb=0, mouse=0)
        except Exception:
            traceback.print_exc()


def watcher():
    while True:
        time.sleep(0.1)
        try:
            with lock:
                now = time.time()
                expired = [n for n, end in active.items() if now >= end]
            if expired:
                clear("timer", expired)
        except Exception:
            traceback.print_exc()


# ---------------- PC memory warning ----------------
# Shows a banner on YOUR screen (not on stream) when the PC's memory is nearly full, naming the biggest apps.
PC_RAM_WARN_PERCENT = 85
# Never named in the "PC memory is full" banner, because you need them while live: everything Start Stream.bat
# opens (BetterTok, Spotify, LIVE Studio, the jumpscare bot, this script), plus Fortnite and Windows' own memory.
# Names as Task Manager's Details tab shows them, without ".exe".
DO_NOT_CLOSE = {"tiktok live studio", "bettertok-desktop", "spotify", "node", "python", "pythonw", "py",
                "discord", "fortniteclient-win64-shipping", "memory compression", "system"}


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", wt.DWORD), ("dwMemoryLoad", wt.DWORD)] + \
               [(n, ctypes.c_ulonglong) for n in ("total", "avail", "totalPage", "availPage",
                                                   "totalVirtual", "availVirtual", "availExtended")]


# Every minute it also writes which apps are using the CPU and memory to
# Stream Reports\apps-<date>.csv, so Stream Report can show what was hogging the PC.
APP_LOG_DIR = stream_config.folder("reports_folder", "Stream Reports")
APP_LOG_TOP = 10        # how many of the busiest apps to write each minute
APP_LOG_MIN_MB = 500    # plus any app using more memory than this


class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD)] + \
               [(n, ctypes.c_size_t) for n in ("PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                                               "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                                               "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]


def _ft(f):
    return (f.dwHighDateTime << 32 | f.dwLowDateTime) / 1e7  # FILETIME -> seconds


def _app_usage():
    """{app name: [cpu seconds used so far, memory MB]} for every process we're allowed to look at."""
    k32, psapi = ctypes.windll.kernel32, ctypes.windll.psapi
    k32.OpenProcess.restype = wt.HANDLE
    pids = (wt.DWORD * 4096)()
    got = wt.DWORD()
    psapi.EnumProcesses(pids, ctypes.sizeof(pids), ctypes.byref(got))
    apps = {}
    for pid in pids[:got.value // 4]:
        h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            continue
        try:
            path = _process_path(k32, h)
            if not path:
                continue
            name = os.path.splitext(os.path.basename(path))[0]
            t = [wt.FILETIME() for _ in range(4)]
            k32.GetProcessTimes(h, *[ctypes.byref(x) for x in t])
            mem = PROCESS_MEMORY_COUNTERS(cb=ctypes.sizeof(PROCESS_MEMORY_COUNTERS))
            psapi.GetProcessMemoryInfo(h, ctypes.byref(mem), mem.cb)
            a = apps.setdefault(name, [0.0, 0.0])
            a[0] += _ft(t[2]) + _ft(t[3])
            a[1] += mem.WorkingSetSize / 1024 / 1024
        finally:
            k32.CloseHandle(h)
    return apps


def _cpu_times():
    idle, kern, user = wt.FILETIME(), wt.FILETIME(), wt.FILETIME()
    ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kern), ctypes.byref(user))
    return _ft(idle), _ft(kern) + _ft(user)  # kernel time includes idle time


def _write_app_log(ram, cpu, rows):
    os.makedirs(APP_LOG_DIR, exist_ok=True)
    path = os.path.join(APP_LOG_DIR, f"apps-{time.strftime('%Y-%m-%d')}.csv")
    new = not os.path.exists(path)
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as f:
        if new:
            f.write("time,app,cpu_percent,memory_mb\n")
        f.write(f"{now},_WHOLE PC (RAM % in memory column),{cpu:.1f},{ram}\n")
        for name, c, mb in rows:
            f.write(f"{now},{name.replace(',', ' ')},{c:.1f},{mb:.0f}\n")


def memory_watcher():
    ram_warned = False
    cores = os.cpu_count() or 1
    before, sys_before, t_before = _app_usage(), _cpu_times(), time.time()
    while True:
        time.sleep(60)
        try:
            after, sys_after, t_after = _app_usage(), _cpu_times(), time.time()
            secs, t_before = max(1.0, t_after - t_before), t_after
            idle = sys_after[0] - sys_before[0]
            total = sys_after[1] - sys_before[1]
            pc_cpu = 100 * (1 - idle / total) if total else 0
            usage = []  # (name, cpu % of the whole PC, MB)
            for name, (cpu, mb) in after.items():
                used = max(0.0, cpu - before.get(name, [cpu])[0])
                usage.append((name, 100 * used / secs / cores, mb))
            before, sys_before = after, sys_after
            m = MEMORYSTATUSEX(dwLength=ctypes.sizeof(MEMORYSTATUSEX))
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            usage.sort(key=lambda u: -u[1])
            rows = usage[:APP_LOG_TOP] + [u for u in usage[APP_LOG_TOP:] if u[2] >= APP_LOG_MIN_MB]
            try:
                _write_app_log(m.dwMemoryLoad, pc_cpu, rows)
            except OSError:
                pass  # e.g. the file is open in Excel - skip this minute
            if m.dwMemoryLoad >= PC_RAM_WARN_PERCENT and not ram_warned:
                hogs = [u for u in sorted(usage, key=lambda u: -u[2])
                        if u[0].lower() not in DO_NOT_CLOSE and not u[0].lower().startswith("python")][:3]
                biggest = ", ".join(f"{n} {mb / 1024:.1f} GB" for n, _, mb in hogs)
                popups.put((f"PC memory is {m.dwMemoryLoad}% full", f"Biggest: {biggest}"))
                log(f"{time.strftime('%H:%M:%S')} - PC memory at {m.dwMemoryLoad}%")
                ram_warned = True
            elif m.dwMemoryLoad < PC_RAM_WARN_PERCENT - 5:
                ram_warned = False  # warn again only after it has dropped back down
        except Exception:
            traceback.print_exc()


# ---------------- Discord jumpscare ----------------
# A tiny Discord bot built in, using only what comes with Python: it connects to Discord's gateway
# (a websocket), watches one channel for the command, and reacts with a tick or a no-entry sign.
DISCORD_CHANNEL_ID = stream_config.get("discord_channel_id", "")
DISCORD_COMMAND = "!jumpscare"
DISCORD_MAX_PER_DAY = 3   # per person, resets at midnight (your PC's time)
DISCORD_EFFECT = "jumpscare"
DISCORD_INTENTS = 1 | 512 | 32768  # guilds, guild messages, message content
discord_status = {"state": "off"}


def _jumpscare_folder():
    return os.path.join(HERE, "Tiktok Jumpscare")


def _discord_token():
    """From config.json, or discord_token.txt, or else from the old bot.js (so nothing has to be copied over)."""
    token = stream_config.get("discord_token")
    if token:
        return token
    folder = _jumpscare_folder()
    try:
        with open(os.path.join(folder, "discord_token.txt"), encoding="utf-8") as f:
            token = f.read().strip()
        if token:
            return token
    except OSError:
        pass
    try:
        with open(os.path.join(folder, "bot.js"), encoding="utf-8") as f:
            m = re.search(r"DISCORD_TOKEN\s*=\s*'([^']+)'", f.read())
        if m and "PASTE_YOUR" not in m.group(1):
            return m.group(1)
    except OSError:
        pass
    return None


_jumpscare_lock = threading.Lock()  # the Discord bot and the panel both read and write the counts


def _jumpscare_path(file="jumpscare-state.json"):
    return os.path.join(_jumpscare_folder(), file)


def _jumpscare_today():
    return time.strftime("%a %b %d %Y")  # same format the old bot.js saved, e.g. "Thu Oct 23 2026"


def _read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _write_json(path, data):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass


def _discord_allowed(user_id, name="", avatar=None):
    """Counts this use against the person's daily limit. False if they're out for today."""
    with _jumpscare_lock:
        path = _jumpscare_path()
        today = _jumpscare_today()
        state = _read_json(path)
        entry = state.get(user_id) or {}
        used = entry.get("count", 0) if entry.get("date") == today else 0
        if used >= DISCORD_MAX_PER_DAY:
            return False
        state[user_id] = {"date": today, "count": used + 1, "name": name or entry.get("name", ""),
                          "avatar": avatar or entry.get("avatar")}
        _write_json(path, state)
        return True


def _discord_avatar(user_id, avatar):
    """The person's Discord profile picture, or Discord's default one if they have none (or it wasn't saved)."""
    uid = str(user_id)
    if avatar and re.fullmatch(r"(a_)?[0-9a-f]{32}", str(avatar)):
        return f"https://cdn.discordapp.com/avatars/{uid}/{avatar}.png?size=64"
    return f"https://cdn.discordapp.com/embed/avatars/{(int(uid) >> 22) % 6 if uid.isdigit() else 0}.png"


def jumpscare_counts():
    """Today's Discord jumpscares per person, most used first: [{"name", "avatar", "used", "left"}]."""
    with _jumpscare_lock:
        state = _read_json(_jumpscare_path())
    today = _jumpscare_today()
    people = [{"name": e.get("name") or f"Discord user ...{str(uid)[-4:]}",  # the old bot.js didn't save names
               "avatar": _discord_avatar(uid, e.get("avatar")), "used": e.get("count", 0), "left": max(0, DISCORD_MAX_PER_DAY - e.get("count", 0))}
              for uid, e in state.items() if isinstance(e, dict) and e.get("date") == today and e.get("count")]
    return sorted(people, key=lambda p: (-p["used"], p["name"].lower()))


# "Jumpscares Reset @everyone" in the Discord channel when you reset the limits. Switched on and off from the
# test panel, and remembered in Tiktok Jumpscare\jumpscare-settings.json.
JUMPSCARE_RESET_MESSAGE = "Jumpscares Reset @everyone"


def reset_announce_on():
    return _read_json(_jumpscare_path("jumpscare-settings.json")).get("announce_reset", True)


def set_reset_announce(on):
    path = _jumpscare_path("jumpscare-settings.json")
    with _jumpscare_lock:
        settings = _read_json(path)
        settings["announce_reset"] = bool(on)
        _write_json(path, settings)
    log(f"{time.strftime('%H:%M:%S')} - Discord reset message turned {'on' if on else 'off'}")


def reset_jumpscares(source):
    """Gives everyone their jumpscares back for today, and tells the Discord channel if that's switched on.
    Returns True if the Discord message is being sent."""
    with _jumpscare_lock:
        try:
            os.remove(_jumpscare_path())
        except OSError:
            pass
    log(f"{time.strftime('%H:%M:%S')} - Discord jumpscares reset ({source})")
    token = _discord_token()
    if not (reset_announce_on() and token and DISCORD_CHANNEL_ID):
        return False
    _discord_post(token, DISCORD_CHANNEL_ID, JUMPSCARE_RESET_MESSAGE)
    return True


def _discord_post(token, channel, text):
    def go():
        body = json.dumps({"content": text, "allowed_mentions": {"parse": ["everyone"]}}).encode()
        req = urllib.request.Request(f"https://discord.com/api/v10/channels/{channel}/messages", data=body,
                                     method="POST", headers={"Authorization": f"Bot {token}",
                                                             "Content-Type": "application/json",
                                                             "User-Agent": "DiscordBot (fortnite-chaos, 1.0)"})
        try:
            urllib.request.urlopen(req, timeout=10).close()
        except urllib.error.HTTPError as e:
            why = (" - give the bot Send Messages in that channel" if e.code == 403 else "")
            log(f"{time.strftime('%H:%M:%S')} - Discord: couldn't send the reset message (error {e.code}){why}")
        except Exception as e:
            log(f"{time.strftime('%H:%M:%S')} - Discord: couldn't send the reset message: {e}")
    threading.Thread(target=go, daemon=True).start()


def _discord_react(token, channel, message, emoji):
    def go():
        url = (f"https://discord.com/api/v10/channels/{channel}/messages/{message}"
               f"/reactions/{quote(emoji)}/@me")
        req = urllib.request.Request(url, method="PUT", data=b"", headers={
            "Authorization": f"Bot {token}", "User-Agent": "DiscordBot (fortnite-chaos, 1.0)"})
        try:
            urllib.request.urlopen(req, timeout=10).close()
        except Exception:
            pass  # a missing reaction is no big deal
    threading.Thread(target=go, daemon=True).start()


class _Websocket:
    """Just enough of a websocket client for Discord's gateway. Everything runs on one thread."""

    def __init__(self, host, path, headers=None):
        raw = socket.create_connection((host, 443), timeout=15)
        self.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
        key = base64.b64encode(os.urandom(16)).decode()
        extra = "".join(f"{k}: {v}\r\n" for k, v in (headers or {}).items())
        self.sock.sendall((f"GET {path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\n"
                           f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n"
                           f"Sec-WebSocket-Version: 13\r\n{extra}\r\n").encode())
        head = b""
        while b"\r\n\r\n" not in head:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise ConnectionError("gateway closed during handshake")
            head += chunk
        head, self.buf = head.split(b"\r\n\r\n", 1)
        if b" 101 " not in head.split(b"\r\n", 1)[0]:
            raise ConnectionError("gateway refused the websocket: " + head.split(b"\r\n", 1)[0].decode(errors="ignore"))
        self.sock.settimeout(1.0)  # recv wakes up every second so heartbeats go out on time
        self.parts = b""

    def send(self, obj, opcode=1):
        data = obj if isinstance(obj, bytes) else json.dumps(obj).encode()
        mask = os.urandom(4)
        n = len(data)
        head = bytes([0x80 | opcode])
        head += bytes([0x80 | n]) if n < 126 else (bytes([0x80 | 126]) + struct.pack(">H", n) if n < 65536
                                                    else bytes([0x80 | 127]) + struct.pack(">Q", n))
        self.sock.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _frame(self):
        """One complete frame from the buffer as (fin, opcode, payload), or None if more bytes are needed."""
        b = self.buf
        if len(b) < 2:
            return None
        n, i = b[1] & 0x7F, 2
        if n == 126:
            if len(b) < 4:
                return None
            n, i = struct.unpack(">H", b[2:4])[0], 4
        elif n == 127:
            if len(b) < 10:
                return None
            n, i = struct.unpack(">Q", b[2:10])[0], 10
        if len(b) < i + n:
            return None
        self.buf = b[i + n:]
        return b[0] & 0x80, b[0] & 0x0F, b[i:i + n]

    def recv(self):
        """The next JSON message, or None if nothing arrived within a second."""
        while True:
            frame = self._frame()
            if frame is None:
                try:
                    chunk = self.sock.recv(65536)
                except socket.timeout:
                    return None
                if not chunk:
                    raise ConnectionError("gateway closed the connection")
                self.buf += chunk
                continue
            fin, op, payload = frame
            if op == 8:  # close
                code = struct.unpack(">H", payload[:2])[0] if len(payload) >= 2 else 0
                raise ConnectionError(f"gateway closed ({code})", code)
            if op == 9:  # ping
                self.send(payload, opcode=10)
                continue
            if op in (0, 1, 2):
                self.parts += payload
                if fin:
                    msg, self.parts = self.parts, b""
                    return json.loads(msg)

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


def _discord_session(token):
    ws = _Websocket("gateway.discord.gg", "/?v=10&encoding=json")
    try:
        hello = None
        while hello is None:
            hello = ws.recv()
        interval = hello["d"]["heartbeat_interval"] / 1000
        ws.send({"op": 2, "d": {"token": token, "intents": DISCORD_INTENTS,
                                "properties": {"os": "windows", "browser": "fortnite-chaos", "device": "fortnite-chaos"}}})
        seq, acked = None, True
        next_beat = time.time() + interval * random.random()
        while True:
            if time.time() >= next_beat:
                if not acked:
                    raise ConnectionError("Discord stopped answering heartbeats")
                ws.send({"op": 1, "d": seq})
                acked, next_beat = False, time.time() + interval
            msg = ws.recv()
            if msg is None:
                continue
            seq = msg.get("s") or seq
            op = msg.get("op")
            if op == 11:
                acked = True
            elif op == 1:
                ws.send({"op": 1, "d": seq})
            elif op in (7, 9):  # Discord asked us to reconnect
                raise ConnectionError("Discord asked for a reconnect")
            elif op == 0 and msg.get("t") == "READY":
                me = msg["d"]["user"]
                discord_status["state"] = "connected"
                log(f"Discord: connected as {me.get('username')}, watching for {DISCORD_COMMAND}")
            elif op == 0 and msg.get("t") == "MESSAGE_CREATE":
                _discord_message(token, msg["d"])
    finally:
        ws.close()


def _discord_message(token, m):
    if m.get("author", {}).get("bot") or m.get("channel_id") != DISCORD_CHANNEL_ID:
        return
    if (m.get("content") or "").strip().lower() != DISCORD_COMMAND:
        return
    author = m["author"]
    name = author.get("global_name") or author.get("username") or "Someone"
    if not _discord_allowed(author["id"], name, author.get("avatar")):
        log(f"{time.strftime('%H:%M:%S')} - Discord: {name} is out of jumpscares for today")
        _discord_react(token, m["channel_id"], m["id"], "\U0001F6AB")
        return
    threading.Thread(target=activate, args=(DISCORD_EFFECT,),
                     kwargs={"who": name, "gift": "a Discord jumpscare", "counted": False}, daemon=True).start()
    _discord_react(token, m["channel_id"], m["id"], "✅")


# TikTok viewers can use the Discord jumpscare too: "!jumpscare" in TikTok chat (from the BetterTok live feed),
# or a BetterTok command action sending a webhook to /command/jumpscare. Either way it's treated exactly like
# one typed in Discord: same effect, same label, and the same 3-a-day limit per person, shown in the panel's list.
TIKTOK_COMMAND_REPEAT_SECONDS = 10  # the same viewer's command arriving from the live feed AND a webhook fires once
_tiktok_recent = {}
# Only superfans (TikTok's paid LIVE subscribers) can use it. BetterTok puts "is_subscriber" (true/false) and
# "subscriber_level" (0 when not one) on every comment: https://bettertok.app/developer-api. Not "is_fan_club_member":
# the fan club is free to join. config.json "superfans" (a list of @handles) lets someone in by hand.
# handles: only the viewer's unique id / @handle, never a display name - anyone can change their display name
# to a listed superfan's handle.
def _is_superfan(data, handles=()):
    extra = {str(n).strip().lstrip("@").lower() for n in (stream_config.get("superfans") or []) if str(n).strip()}
    if any(str(i).strip().lstrip("@").lower() in extra for i in handles if i):
        return True
    flag = _first(data, ("is_subscriber", "issubscriber"))
    if str(flag).strip().lower() in ("true", "1", "yes"):
        return True
    try:
        return float(_first(data, ("subscriber_level", "subscriberlevel")) or 0) > 0
    except ValueError:
        return False


def tiktok_jumpscare(ids, name, source, data=None, handles=()):
    """A TikTok viewer's !jumpscare. ids: their viewer id / @handle / name, most reliable first. handles: only
    their unique id / @handle, for config.json's "superfans" list. data: everything BetterTok sent about it, to
    check they're a superfan. Returns "fired", "out" (used all 3 today),
    "not superfan", "repeat" (same command seen twice) or "no viewer"."""
    uid = next((str(i).strip().lower() for i in ids if i and str(i).strip()), "")
    name = _clean(name) or _clean(uid) or "Someone"
    if not uid:
        log(f"{time.strftime('%H:%M:%S')} - TikTok !jumpscare ({source}) skipped: no viewer name in it")
        return "no viewer"
    if not _is_superfan(data, handles):
        log(f"{time.strftime('%H:%M:%S')} - TikTok: {name} isn't a superfan, no jumpscare ({source})")
        return "not superfan"
    now = time.time()
    with _jumpscare_lock:
        if now - _tiktok_recent.get(uid, 0) < TIKTOK_COMMAND_REPEAT_SECONDS:
            return "repeat"
        _tiktok_recent[uid] = now
    if not _discord_allowed("tiktok:" + uid, name):
        log(f"{time.strftime('%H:%M:%S')} - TikTok: {name} is out of jumpscares for today ({source})")
        return "out"
    log(f"{time.strftime('%H:%M:%S')} - TikTok: {name} used !jumpscare ({source})")
    threading.Thread(target=activate, args=(DISCORD_EFFECT,),
                     kwargs={"who": name, "gift": "a Discord jumpscare", "counted": False}, daemon=True).start()
    return "fired"


def discord_bot():
    token = _discord_token()
    if not token or not DISCORD_CHANNEL_ID:
        log("  note: no Discord token or channel in config.json, the Discord jumpscare is off")
        return
    wait = 5
    while True:
        discord_status["state"] = "connecting"
        try:
            _discord_session(token)
        except Exception as e:
            code = e.args[1] if isinstance(e, ConnectionError) and len(e.args) > 1 else None
            if code in (4004, 4014):
                discord_status["state"] = "error"
                log("Discord: " + ("the bot token was rejected" if code == 4004 else
                                   "turn on Message Content Intent for the bot in the Discord developer portal")
                    + " - the Discord jumpscare is off")
                return
            if discord_status["state"] == "connected":
                wait = 5  # it was working, so try again soon
            discord_status["state"] = "reconnecting"
            log(f"{time.strftime('%H:%M:%S')} - Discord: {e.args[0] if e.args else e} - reconnecting in {wait}s")
        time.sleep(wait)
        wait = min(wait * 2, 60)  # back off while Discord can't be reached


# ---------------- BetterTok Developer API (live TikTok events, straight from BetterTok) ----------------
# Replaces the BetterTok webhook actions: no "one rule per event" or switched-off action can get in the way.
# config.json:  "bettertok_api_key": "btk_live_...",                 (Developer tab > Keys)
#               "bettertok_gifts": {"Heart Me": "random", "Sunglasses": "random"},   gift name -> effect
#               "bettertok_follow": "random"                        effect for a follow ("" = nothing)
BETTERTOK_HOST = "api.bettertok.app"
BETTERTOK_PATH = "/api/v1/developer/stream"
BETTERTOK_MAX_PER_COMBO = 5     # a 10x combo fires this many effects at most...
BETTERTOK_COMBO_GAP = 1.5       # ...this many seconds apart
bettertok_status = {"state": "off"}
_bettertok_seen = []            # recent event ids, so a resent event never fires twice


def _bettertok_effect(route):
    route = str(route or "").strip().strip("/").lower()
    return route if route in ACTIVATE_ROUTES else None


_follows_today = {"date": "", "keys": set()}  # lower-case follower ids/names whose follow already fired today
_dedupe_lock = threading.Lock()
# BetterTok's own test buttons send these made-up @handles in a webhook's "username". They fire every time, so
# testing a follow action works more than once a day. Matched exactly, capitals and all: real TikTok @handles are
# lower case, so no real viewer can match, and display names ("Preview User") never count - anyone can pick one.
TEST_HANDLES = {"PreviewUser", "TestUser"}


def _keys(names):
    return {str(n).strip().lower() for n in names if n and str(n).strip()}


def _seed_follows():
    """Followers from today's events log, so a restart doesn't let them fire again. Call with _dedupe_lock held."""
    today = time.strftime("%Y-%m-%d")
    if _follows_today["date"] == today:
        return
    _follows_today.update(date=today, keys=set())
    try:
        with open(os.path.join(APP_LOG_DIR, f"events-{today}.csv"), encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row.get("gift") == "a follow" and row.get("who"):
                    _follows_today["keys"].add(row["who"].strip().lower())
    except OSError:
        pass


def follow_is_repeat(names, test=False):
    """True if this viewer's follow already fired today (refollowing, or the webhook and live feed both
    sending it). Otherwise remembers them and returns False. test: a BetterTok test (see _is_test_viewer)."""
    if test:
        return False  # a BetterTok test, never remembered
    keys = _keys(names)
    with _dedupe_lock:
        _seed_follows()
        if keys & _follows_today["keys"]:
            return True
        _follows_today["keys"] |= keys
    return False


def on_follow(names, who, source, test=False):
    """Fire config.json's "bettertok_follow" effect for a new follower. Follows come from the live feed and
    from a BetterTok webhook (/follow) - BetterTok's test follow only goes to webhooks. Each viewer fires
    once a day, so unfollow + follow again doesn't fire another one."""
    name = _bettertok_effect(stream_config.get("bettertok_follow", ""))
    if not name:
        return None
    if follow_is_repeat(names, test):
        log(f"{time.strftime('%H:%M:%S')} - follow from {who or 'someone'} ({source}) already fired today, skipped")
        return None
    # a follow isn't a gift: no combo meter, no top sender
    threading.Thread(target=activate, args=(name, None, who, "a follow"),
                     kwargs={"counted": False}, daemon=True).start()
    return name


def _bettertok_event(evt):
    """One event from the stream: fire what config.json says for it."""
    if not isinstance(evt, dict) or not isinstance(evt.get("data"), dict):
        return
    if evt.get("id"):
        if evt["id"] in _bettertok_seen:
            return
        _bettertok_seen.append(evt["id"])
        del _bettertok_seen[:-200]
    kind, d = evt.get("type"), evt["data"]
    who = d.get("display_name") or d.get("viewer_username") or ""
    if kind == "gift":
        gifts = stream_config.get("bettertok_gifts", {})
        gift = d.get("gift_name") or ""
        route = next((r for g, r in (gifts.items() if isinstance(gifts, dict) else [])
                      if _gift_key(str(g)) == _gift_key(gift)), None)
        name = _bettertok_effect(route)
        if not name:
            return
        try:
            count = int(d.get("gift_count") or 1)
        except (TypeError, ValueError):
            count = 1
        for i in range(max(1, min(count, BETTERTOK_MAX_PER_COMBO))):  # one effect per gift in the combo
            threading.Timer(i * BETTERTOK_COMBO_GAP, activate, (name, None, who, gift)).start()
    elif kind == "follow":
        on_follow([d.get("viewer_id"), d.get("viewer_username"), d.get("display_name")], who, "live feed")
    elif kind == "comment":
        text = d.get("comment") or ""
        if text.strip().lower() == DISCORD_COMMAND:  # "!jumpscare" in TikTok chat works like it does in Discord
            tiktok_jumpscare([d.get("viewer_id"), d.get("viewer_username"), d.get("display_name")], who, "TikTok chat",
                             evt, handles=[d.get("viewer_id"), d.get("viewer_username")])
        add_chat(_clean(who), text)  # chat votes


def _bettertok_session(key):
    ws = _Websocket(BETTERTOK_HOST, BETTERTOK_PATH, {"Authorization": f"Bearer {key}"})
    try:
        started = time.time()
        while True:
            msg = ws.recv()
            if isinstance(msg, dict) and msg.get("type") == "error":  # e.g. {"code": "UNAUTHORIZED", ...}
                raise ConnectionError(msg.get("message") or "BetterTok sent an error", msg.get("code"))
            # a bad key is refused straight after connecting, so only say "connected" once that's passed
            if bettertok_status["state"] != "connected" and (msg is not None or time.time() - started > 3):
                bettertok_status["state"] = "connected"
                log("BetterTok: connected to your live events")
            if msg is not None:
                _bettertok_event(msg)
    finally:
        ws.close()


def bettertok_events():
    key = stream_config.get("bettertok_api_key")
    if not key:
        log("  note: no bettertok_api_key in config.json, gifts and follows only come in through BetterTok webhooks")
        return
    wait = 5
    while True:
        bettertok_status["state"] = "connecting"
        try:
            _bettertok_session(key)
        except Exception as e:
            text = str(e.args[0] if e.args else e)
            code = e.args[1] if isinstance(e, ConnectionError) and len(e.args) > 1 else None
            if code in ("UNAUTHORIZED", "FORBIDDEN", 1008) or " 401 " in text or " 403 " in text:
                bettertok_status["state"] = "error"
                log("BetterTok: the API key was rejected - make a new one in BetterTok's Developer tab"
                    " and put it in config.json as bettertok_api_key")
                return
            if bettertok_status["state"] == "connected":
                wait = 5
            bettertok_status["state"] = "reconnecting"
            log(f"{time.strftime('%H:%M:%S')} - BetterTok: {text} - reconnecting in {wait}s")
        time.sleep(wait)
        wait = min(wait * 2, 60)


# ---------------- viewer overlay (browser source) ----------------
HERE = os.path.dirname(os.path.abspath(__file__))


def _find_file(name):
    for folder in (HERE, os.path.join(HERE, "assets"), os.path.join(HERE, "Tiktok Jumpscare")):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    return None


# Jumpscare clips: every .gif, .webm, .mp4 (or .png) in assets\jumpscares is one; each jumpscare plays a random
# one (never the same one twice in a row), over the game - see-through parts stay see-through. The jumpscare lasts
# as long as the clip (up to JUMPSCARE_MAX_SECONDS), and a video's own sound is played instead of jumpscare.wav.
# With that folder empty, the single jumpscare.png is used, then "BOO!". Videos need ffmpeg.
JUMPSCARE_DIR = os.path.join(HERE, "assets", "jumpscares")
JUMPSCARE_TYPES = {".png": "image/png", ".gif": "image/gif", ".webm": "video/webm", ".mp4": "video/mp4"}
JUMPSCARE_MAX_SECONDS = 4.0
JUMPSCARE_FPS = 24  # desktop overlay frame rate cap for videos
jumpscare_seconds = {}  # clip file -> how long it plays, filled in as the clips load
_last_scare = {"img": None}


_scare_list = {"at": 0.0, "files": []}


def _jumpscare_images():
    """The clip files, re-read at most every 5 seconds: the overlay asks up to 20 times a second, sometimes while
    holding the lock the keyboard hook waits on, and a slow hook gets removed by Windows."""
    now = time.time()
    if now - _scare_list["at"] > 5:
        try:
            files = sorted(f for f in os.listdir(JUMPSCARE_DIR) if os.path.splitext(f)[1].lower() in JUMPSCARE_TYPES)
        except OSError:
            files = []
        _scare_list.update(at=now, files=files)
    return list(_scare_list["files"])


def _ffmpeg(name="ffmpeg"):
    import shutil
    return shutil.which(name)


def _clip_frames(path, max_w, max_h):
    """Decodes a jumpscare clip for the desktop overlay with ffmpeg: yields (PPM frame, seconds shown) per frame,
    scaled to fit max_w x max_h, with see-through parts turned into the overlay's see-through colour (#ff00ff).
    Works for GIFs, PNGs and videos; WebM alpha is kept by asking for the libvpx decoder."""
    exe = _ffmpeg()
    if not exe:
        raise RuntimeError("ffmpeg isn't installed, so the desktop overlay can't play jumpscare clips")
    probe = subprocess.run([_ffmpeg("ffprobe") or "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=codec_name,width,height", "-of", "csv=p=0", path],
                           capture_output=True, text=True, creationflags=0x08000000).stdout.strip().split(",")
    codec, w, h = probe[0], int(probe[1]), int(probe[2])
    k = min(max_w / w, max_h / h)  # fit the screen; small GIFs get blown up with hard pixels
    w, h = int(w * k) // 2 * 2, int(h * k) // 2 * 2
    dec = ["-c:v", "libvpx-vp9"] if codec == "vp9" else ["-c:v", "libvpx"] if codec == "vp8" else []
    graph = (f"[0:v]fps={JUMPSCARE_FPS},scale={w}:{h}:flags={'neighbor' if k > 1.5 else 'bicubic'},format=rgba,"
             f"lut=a=if(gte(val\\,128)\\,255\\,0)[fg];color=c=0xff00ff:s={w}x{h}:r={JUMPSCARE_FPS},format=rgb24[bg];"
             f"[bg][fg]overlay=shortest=1:format=rgb,format=rgb24")  # rgb all the way, so the key colour stays exact
    proc = subprocess.Popen([exe, "-v", "error", *dec, "-i", path, "-t", str(JUMPSCARE_MAX_SECONDS), "-an",
                             "-filter_complex", graph, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, creationflags=0x08000000)
    head, size = b"P6 %d %d 255\n" % (w, h), w * h * 3
    try:
        while True:
            buf = proc.stdout.read(size)
            if len(buf) < size:
                break
            yield head + buf, 1 / JUMPSCARE_FPS
    finally:
        proc.kill()


def _clip_sound(path):
    """A video clip's own sound as a temp .wav, or None if it has none."""
    if os.path.splitext(path)[1].lower() not in (".webm", ".mp4") or not _ffmpeg():
        return None
    import tempfile
    out = os.path.join(tempfile.gettempdir(), "chaos-scare-" + hashlib.md5(path.encode()).hexdigest()[:10] + ".wav")
    r = subprocess.run([_ffmpeg(), "-v", "error", "-y", "-i", path, "-t", str(JUMPSCARE_MAX_SECONDS), "-vn",
                        *_boost_filter(), out], capture_output=True, creationflags=0x08000000)
    return out if r.returncode == 0 and os.path.isfile(out) and os.path.getsize(out) > 1000 else None


def _boost_filter():
    """ffmpeg audio filter that makes a jumpscare JUMPSCARE_VOLUME times louder. The sounds already peak at full
    volume, so a limiter squashes the peaks instead of letting them clip and crackle."""
    if JUMPSCARE_VOLUME == 1.0:
        return []
    return ["-af", f"volume={JUMPSCARE_VOLUME},alimiter=limit=0.98:attack=1:release=20:level=0"]


def _louder_sound(path):
    """jumpscare.wav boosted by JUMPSCARE_VOLUME, as a temp .wav made once. Falls back to the original."""
    if not path or JUMPSCARE_VOLUME == 1.0 or not _ffmpeg():
        return path
    import tempfile
    tag = hashlib.md5(f"{path}|{os.path.getmtime(path)}|{JUMPSCARE_VOLUME}".encode()).hexdigest()[:10]
    out = os.path.join(tempfile.gettempdir(), f"chaos-scare-loud-{tag}.wav")
    if not os.path.isfile(out):
        r = subprocess.run([_ffmpeg(), "-v", "error", "-y", "-i", path, *_boost_filter(), out],
                           capture_output=True, creationflags=0x08000000)
        if r.returncode != 0 or not os.path.isfile(out):
            log("WARNING: couldn't make the jumpscare sound louder, using it as it is")
            return path
    return out


def _pick_jumpscare():
    pics = _jumpscare_images()
    if len(pics) > 1:
        pics = [p for p in pics if p != _last_scare["img"]]
    _last_scare["img"] = random.choice(pics) if pics else None
    return _last_scare["img"]


def _write_wav(filename, sr, frames):
    """Saves 16-bit mono samples as a temp .wav and returns its path."""
    import tempfile
    import wave
    path = os.path.join(tempfile.gettempdir(), filename)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(bytes(frames))
    return path


def make_ring():
    """The flashbang's bang + ringing ears, written to a temp .wav once at startup."""
    sr, dur = 44100, 5.5
    frames = bytearray()
    for i in range(int(sr * dur)):
        t = i / sr
        env = 1.0 if t < 1.5 else max(0.0, 1 - (t - 1.5) / (dur - 1.5))
        s = math.sin(2 * math.pi * 3500 * t) * 0.5 + math.sin(2 * math.pi * 4200 * t) * 0.25
        if t < 0.15:  # the "bang"
            s += random.uniform(-1, 1) * (1 - t / 0.15) * 1.5
        s = max(-1.0, min(1.0, s * env * FLASH_VOLUME))
        frames += struct.pack("<h", int(s * 32767))
    return _write_wav("fortnite_chaos_ring.wav", sr, frames)


def make_creeper_sound():
    """The creeper's fuse hiss, then the boom, written to a temp .wav once at startup."""
    sr, dur = 22050, CREEPER_FUSE + 1.4
    frames = bytearray()
    low = 0.0
    for i in range(int(sr * dur)):
        t = i / sr
        noise = random.uniform(-1, 1)
        if t < CREEPER_FUSE:  # hiss that gets louder and flutters
            s = noise * (0.15 + 0.35 * t / CREEPER_FUSE) * (0.75 + 0.25 * math.sin(2 * math.pi * 11 * t))
        else:  # boom: low rumble that dies away
            b = t - CREEPER_FUSE
            low += (noise - low) * 0.06
            s = (low * 5 + noise * max(0.0, 0.5 - b * 2.5)) * math.exp(-b * 3.2)
        frames += struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32767 * 0.8))
    return _write_wav("fortnite_chaos_creeper.wav", sr, frames)


# Gift pictures (assets\\gifts), found by gift name: "Tiny Diny" finds 002_Tiny_Diny.png
GIFTS_DIR = os.path.join(HERE, "assets", "gifts")
_gift_files = {}


def _gift_key(name):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"^\d+_", "", os.path.splitext(name)[0]).lower())


def _load_gift_files():
    try:
        _gift_files.update({_gift_key(f): f for f in os.listdir(GIFTS_DIR) if f.lower().endswith(".png")})
    except OSError:
        pass


def _gift_icon(gift):
    """The picture's address on this server, or None."""
    key = _gift_key(gift or "")
    return f"/gifts/{key}.png" if key in _gift_files else None


def blink_amount(elapsed):
    """How closed the eyes are right now: 0 open, 1 shut."""
    t = elapsed % BLINK_CYCLE
    if t < 0.35:
        return t / 0.35
    if t < 0.6:
        return 1.0
    if t < 0.95:
        return 1 - (t - 0.6) / 0.35
    return 0.0


DVD_SPEED = (0.23, 0.31)  # DVD bounce: screen-widths and screen-heights per second (different, so it wanders)
DVD_SIZE = 0.24           # logo width, as a fraction of the screen width
DVD_COLORS = ("#ff3b5c", "#ffd84d", "#3fd0ff", "#9b6bff", "#3ecf8e", "#ff8a3d")


def dvd_pos(elapsed, x0, y0):
    """DVD bounce: where the logo is (0-1 across the free space each way), how many walls it has hit, and
    whether it's in a corner. The overlay works this out the same way, so both bounce together."""
    def bounce(p):
        p %= 2
        return p if p < 1 else 2 - p
    px, py = x0 + DVD_SPEED[0] * elapsed, y0 + DVD_SPEED[1] * elapsed
    fx, fy = bounce(px), bounce(py)
    hits = int(px) + int(py)
    corner = min(fx, 1 - fx) < 0.02 and min(fy, 1 - fy) < 0.02
    return fx, fy, hits, corner


def lowhp_pulse(elapsed):
    """Heart pulse: jumps to 1 on each beat, then fades."""
    return math.exp(-(elapsed % LOWHP_BEAT) * 4)


# The creeper's 8x8 face, drawn the same on your screen and on the overlay
CREEPER_FACE = ("GGLGGDGG", "GLGDGGLG", "GKKGGKKD", "DKKGLKKG", "GGDKKGGL", "LGKKKKGG", "GGKKKKDG", "GDKGGKGL")
CREEPER_COLORS = {"G": "#4fa63c", "L": "#6cc24a", "D": "#3b8430", "K": "#111111"}


def flash_alpha(left, total):
    """How white the flashbang is right now: full white, then a fade out."""
    elapsed = total - left
    if elapsed < FLASH_HOLD:
        return 1.0
    return max(0.0, 1 - (elapsed - FLASH_HOLD) / FLASH_FADE)


OVERLAY_HTML = """<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;width:100%;height:100%;background:transparent;overflow:hidden}
.fx{position:fixed;inset:0;display:none}
#blind{background:radial-gradient(circle at 50% 50%,transparent 0 HOLEvh,#000 calc(HOLEvh + 1vh))}
#fog{background:#fff}
#scare.clip{background:none!important}
#scare img,#scare video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;display:none}
#scare{background:#000 center/contain no-repeat url(/jumpscare.png);color:red;font:bold 30vw sans-serif;align-items:center;justify-content:center}
#scare .who{position:absolute;left:0;right:0;bottom:14vh;text-align:center;font:900 6vh 'Segoe UI',Arial,sans-serif;color:#fff;
  text-shadow:0 0 1.2vh #000,0 0 2.4vh #f00,0 .4vh 0 #000;padding:0 4vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#flash{background:#fff}
@font-face{font-family:Lucky;src:url(/font.ttf)}
:root{--glass:radial-gradient(120% 90% at 100% 0%,rgba(255,59,92,.22),transparent 60%),radial-gradient(120% 90% at 0% 100%,rgba(155,107,255,.28),transparent 60%),linear-gradient(170deg,rgba(19,10,46,.94),rgba(42,15,79,.94));
  --edge:.12vh solid rgba(255,255,255,.14);--lift:0 .8vh 3vh rgba(0,0,0,.55);--gold:#ffd84d;--muted:#c9c2e6;--lucky:Lucky,Impact,'Segoe UI',sans-serif}
#timers{position:fixed;left:0;right:0;top:3vh;display:flex;flex-direction:column;align-items:center;gap:1vh;
  font:400 2.6vh var(--lucky);letter-spacing:.1vh;color:#fff;pointer-events:none}
#timers.bottom{top:auto;bottom:3vh}
.pill{min-width:36vh;max-width:90vw;padding:1.1vh 2vh .9vh;border-radius:1.6vh;background:var(--glass);border:var(--edge);
  box-shadow:var(--lift);text-align:center;text-shadow:0 .25vh 0 rgba(0,0,0,.45)}
.pill .t{display:flex;justify-content:space-between;gap:2vh}.pill .s{color:var(--gold)}
.pill .bar{height:.8vh;margin-top:.7vh;border-radius:.4vh;background:rgba(255,255,255,.14);overflow:hidden}
.pill .bar i{display:block;height:100%;border-radius:.4vh;background:linear-gradient(90deg,#ff3b5c,#ffd84d);transition:width .1s linear}
#banner{position:fixed;left:50%;bottom:12vh;transform:translate(-50%,3vh) scale(.96);opacity:0;width:max-content;max-width:90vw;box-sizing:border-box;padding:1.6vh 4vh 1.4vh;
  border-radius:2vh;background:var(--glass);border:var(--edge);box-shadow:var(--lift);text-align:center;
  font-family:'Segoe UI',Arial,sans-serif;pointer-events:none;transition:opacity .25s,transform .3s cubic-bezier(.2,1.4,.4,1)}
#banner.top{bottom:auto;top:3vh}
#banner.on{opacity:1;transform:translate(-50%,0) scale(1)}
#banner .h{font:400 4.4vh/1.05 var(--lucky);letter-spacing:.15vh;color:#fff;text-shadow:0 .35vh 0 #6b1fd1,0 .6vh 1.2vh rgba(0,0,0,.5)}
#banner .d{font:700 2.6vh 'Segoe UI',Arial,sans-serif;color:var(--gold);margin-top:.5vh}
#banner img{height:7vh;display:block;margin:0 auto .4vh}
#fakeban{background:#14507f url(/fakeban_bg.png) center/cover no-repeat;flex-direction:column;align-items:center;text-align:center;padding-top:30vh;box-sizing:border-box}
#fakeban .ico{width:5.4vh;height:5.4vh;border-radius:50%;background:#f03c16;color:#fff;font:4.2vh/5.4vh Impact,sans-serif}
#fakeban .ttl{font:italic 5.75vh/1 Impact,sans-serif;color:#fff;margin-top:1.8vh}
#fakeban .ln{width:99.3vh;height:1.2vh;margin-top:1.7vh;background:#1763e6;clip-path:polygon(0 15%,100% 0,99.3% 100%,.7% 100%)}
#fakeban .msg{font:700 2.7vh/3.35vh 'Segoe UI',Arial,sans-serif;color:#86d4ff;white-space:pre-line;margin-top:1.8vh}
#fakeban .ln+.msg+.ln{margin-top:1.8vh}
#fakeban .btn{width:17.8vh;height:5.2vh;margin-top:2vh;background:#e2d900;color:#14202c;font:3vh/5.2vh Impact,sans-serif}
#bsod{background:#0078d7;color:#fff;font-family:'Segoe UI',Arial,sans-serif;padding:16vh 14vw;box-sizing:border-box}
#bsod b{display:block;font-size:17vh;font-weight:300;line-height:1}#bsod p{font-size:3.4vh;margin:4vh 0 0;max-width:62vw}#bsod small{display:block;font-size:2vh;margin-top:5vh}
#lidt,#lidb{background:#000}
#lowhp{background:radial-gradient(ellipse at center,transparent 45%,rgba(190,0,0,.9) 100%)}
#creeper{pointer-events:none}#creeper canvas{position:absolute;inset:0;width:100%;height:100%}
#dvd{pointer-events:none}
#dvdlogo{position:absolute;left:0;top:0;width:DVDW%;aspect-ratio:2.2;border-radius:50%/42%;display:flex;align-items:center;justify-content:center;
  font:400 min(9vw,9vh) Lucky,Impact,sans-serif;letter-spacing:.4vh;color:#14092b;box-shadow:0 .8vh 2.4vh rgba(0,0,0,.45);transition:background .15s}
#dvdlogo small{position:absolute;bottom:14%;font:800 min(1.6vw,1.6vh) 'Segoe UI',Arial,sans-serif;letter-spacing:.5vh}
#wheelbox{position:fixed;left:50%;top:50%;width:36vh;height:36vh;margin:-18vh 0 0 -18vh;display:none;filter:drop-shadow(0 .6vh 2vh rgba(0,0,0,.7))}
#wheelbox svg{width:100%;height:100%;display:block}
#wheelarrow{position:absolute;left:50%;top:-1.6vh;margin-left:-1.5vh;border-left:1.5vh solid transparent;border-right:1.5vh solid transparent;border-top:3vh solid #fff}
#combo{position:fixed;left:2vh;bottom:3vh;width:30vh;box-sizing:border-box;display:none;padding:1.1vh 1.6vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);box-shadow:var(--lift);color:#fff;font:400 2.3vh var(--lucky);letter-spacing:.1vh;text-shadow:0 .25vh 0 rgba(0,0,0,.45)}
#combo .t{display:flex;justify-content:space-between}#combo .s{color:var(--gold)}
#combo .bar{height:1vh;margin-top:.7vh;border-radius:.5vh;background:rgba(255,255,255,.14);overflow:hidden}
#combo .bar i{display:block;height:100%;border-radius:.5vh;background:linear-gradient(90deg,#ffd84d,#ff3b5c);transition:width .2s}
#top{position:fixed;left:2vh;bottom:19.5vh;width:30vh;box-sizing:border-box;display:none;padding:1.4vh 2vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);border-left:.6vh solid var(--gold);box-shadow:var(--lift);color:#fff;font:700 2.3vh 'Segoe UI',Arial,sans-serif}
#top h3{margin:0 0 .8vh;font:400 2.5vh var(--lucky);letter-spacing:.1vh;color:var(--gold)}#top div{display:flex;justify-content:space-between;gap:1vh;margin-top:.4vh}
#top span:first-child{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#top span:last-child{font-family:var(--lucky);color:var(--gold)}
#vote{position:fixed;right:2vh;bottom:3vh;width:34vh;display:none;box-sizing:border-box;padding:1.3vh 1.6vh;
  border-radius:1.6vh;background:var(--glass);border:var(--edge);border-left:.6vh solid #3fd0ff;box-shadow:var(--lift);color:#fff;font:700 2.1vh 'Segoe UI',Arial,sans-serif}
#vote h3{margin:0 0 .8vh;font:400 2.3vh var(--lucky);letter-spacing:.1vh;color:#3fd0ff;display:flex;justify-content:space-between}
#vote .o{display:grid;grid-template-columns:3vh 1fr 3vh;align-items:center;gap:.8vh;margin-top:.5vh;padding:.4vh .7vh;border-radius:.9vh;background:rgba(255,255,255,.06)}
#vote .o b{font:400 2.2vh var(--lucky);color:var(--gold)}#vote .o.win{background:#ff3b5c;box-shadow:0 0 1.6vh rgba(255,59,92,.7)}
#vote .bar{grid-column:2/4;height:.7vh;border-radius:.4vh;background:rgba(255,255,255,.15);overflow:hidden}
#vote .bar i{display:block;height:100%;background:linear-gradient(90deg,#3fd0ff,#ffd84d);transition:width .3s}
#fakeban .by{font:700 2.2vh 'Segoe UI',Arial,sans-serif;color:#86d4ff;margin-top:2.2vh}
#creeperby{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;color:#fff;
  font:min(9vh,9vw)/1 Impact,sans-serif;text-shadow:0 0 2vh #000}
#menu{position:fixed;right:2vh;top:5vh;width:54vh;box-sizing:border-box;display:none;padding:1.8vh 1.8vh 1.3vh;border-radius:2.4vh;
  background:var(--glass);border:var(--edge);box-shadow:var(--lift);color:#fff;font-family:'Segoe UI',Arial,sans-serif;animation:menuin .4s cubic-bezier(.2,1.3,.4,1)}
@keyframes menuin{from{opacity:0;transform:translateX(3vh) scale(.97)}to{opacity:1;transform:none}}
#menu .mh{text-align:center;margin-bottom:.4vh}
#menu .mh b{display:block;font:400 4.6vh/.95 var(--lucky);letter-spacing:.2vh;background:linear-gradient(180deg,#fff 35%,#ffd84d);
  -webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 .45vh 0 #6b1fd1) drop-shadow(0 .8vh 1.2vh rgba(0,0,0,.5))}
#menu .mh i{display:block;font:400 1.9vh var(--lucky);font-style:normal;letter-spacing:.1vh;color:var(--gold);margin-top:.6vh;text-shadow:0 .25vh 0 rgba(0,0,0,.35)}
#menu .sh{display:flex;align-items:center;gap:1vh;margin:1.1vh 0 .6vh}
#menu .sh h3{margin:0;font:400 2.3vh var(--lucky);letter-spacing:.15vh;color:var(--c);text-transform:uppercase}
#menu .sh span{flex:1;height:.35vh;border-radius:.3vh;background:linear-gradient(90deg,var(--c),transparent)}
#menu .g{display:grid;grid-template-columns:1fr 1fr;gap:.55vh}
#menu .it{display:flex;align-items:center;gap:.8vh;min-width:0;padding:.45vh .7vh .45vh .6vh;border-radius:1.1vh;background:rgba(255,255,255,.07);
  border:.1vh solid rgba(255,255,255,.12);border-left:.5vh solid var(--c);transition:background .2s,box-shadow .2s}
#menu .it:last-child:nth-child(odd){grid-column:1/-1}
#menu .it.on{background:rgba(255,255,255,.18);box-shadow:0 0 0 .2vh var(--c),0 0 1.8vh var(--c)}
#menu .ic{flex:none;width:3.1vh;height:3.1vh;border-radius:.8vh;display:grid;place-items:center;font-size:1.8vh;background:rgba(255,255,255,.09)}
#menu .ic img{max-width:2.9vh;max-height:2.9vh}
#menu .tx{flex:1;min-width:0}
#menu .nm{font:400 1.75vh/1.1 var(--lucky);letter-spacing:.06vh;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#menu .ds{font:600 1.2vh/1.2 'Segoe UI',Arial,sans-serif;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#menu .tm{flex:none;font:400 1.45vh var(--lucky);padding:.35vh .6vh .1vh;border-radius:.7vh;background:var(--c);color:#14092b}
#menu .mf{margin-top:1.1vh;text-align:center;font:700 1.45vh 'Segoe UI',Arial,sans-serif;color:var(--muted)}
#menu .mf b{font:400 1.7vh var(--lucky);letter-spacing:.08vh;color:var(--gold)}
</style></head><body>
<div id="blind" class="fx"></div><div id="fog" class="fx"></div>
<div id="lowhp" class="fx"></div>
<div id="lidt" class="fx"></div><div id="lidb" class="fx"></div>
<div id="creeper" class="fx"><canvas id="crater"></canvas><canvas id="face"></canvas><div id="creeperby"></div></div>
<div id="dvd" class="fx"><div id="dvdlogo">DVD<small>CHAOS VIDEO</small></div></div>
<div id="fakeban" class="fx"><div class="ico">!</div><div class="ttl">__BAN_TITLE__</div><div class="ln"></div><div class="msg">__BAN_TEXT__</div><div class="ln"></div><div class="btn">CONTINUE</div><div class="by"></div></div>
<div id="bsod" class="fx"><b>:(</b><p>Your PC ran into a problem and needs to restart. We're just collecting some error info, and then we'll restart for you.</p><p>20% complete</p><small>Stop code: <span id="bsodcode">TOO_MANY_GIFTS</span></small></div>
<div id="scare" class="fx"><img alt=""><video muted playsinline></video><span class="boo"></span><div class="who"></div></div><div id="flash" class="fx"></div>
<div id="menu"></div>
<div id="vote"></div>
<div id="timers"></div>
<div id="combo"><div class="t"><span>GIFT COMBO</span><span class="s"></span></div><div class="bar"><i></i></div></div>
<div id="top"></div>
<div id="wheelbox"><div id="wheelarrow"></div><div id="wheel"></div></div>
<div id="banner"><div class="h"></div><div class="d"></div></div>
<script>
const $=id=>document.getElementById(id);
const timerPos=new URLSearchParams(location.search).get('timer')||'top';
if(timerPos==='bottom'){$('timers').className='bottom';$('banner').classList.add('top');}
let bannerId=null;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const SPIN=__SPIN__,FUSE=__FUSE__,BLAST=__BLAST__,CRATER_R=__CRATER__;
let wheelId=null,creeperOn=false,lastMenu='',lastTop='';
const WC=['#ff3b5c','#ffcf40','#3fd0ff','#9b6bff'];
function drawWheel(w){
  const R=100,seg=360/w.names.length;let out='';
  w.names.forEach((n,i)=>{
    const a=(i*seg-90)*Math.PI/180,b=((i+1)*seg-90)*Math.PI/180,mid=i*seg+seg/2;
    out+='<path d="M0 0L'+R*Math.cos(a)+' '+R*Math.sin(a)+'A'+R+' '+R+' 0 0 1 '+R*Math.cos(b)+' '+R*Math.sin(b)+'Z" fill="'+WC[i%4]+'" stroke="#111"/>';
    out+='<text transform="rotate('+(mid-90)+') translate(94 3.5)" text-anchor="end" font-size="10" font-weight="800" font-family="Segoe UI,Arial" fill="#111">'+esc(n)+'</text>';
  });
  $('wheel').innerHTML='<svg viewBox="-102 -102 204 204"><g id="wg">'+out+'</g></svg>';
  const g=$('wg'),to=360*5-(w.pick*seg+seg/2);
  g.style.transition='none';g.style.transform='rotate(0deg)';
  requestAnimationFrame(()=>requestAnimationFrame(()=>{
    g.style.transition='transform '+SPIN+'s cubic-bezier(.12,.75,.2,1)';g.style.transform='rotate('+to+'deg)';}));
}
function lid(el,a,top){
  let pts=top?['0% 0%','100% 0%']:['0% 100%','100% 100%'];
  for(let i=16;i>=0;i--){const x=i/16,y=a*55*(1+.45*Math.pow(2*x-1,2));pts.push(x*100+'% '+(top?y:100-y)+'%');}
  el.style.clipPath='polygon('+pts.join(',')+')';
}
const FACE=__FACE__,FC=__FC__;
function drawFace(){
  const c=$('face');c.width=innerWidth;c.height=innerHeight;const x=c.getContext('2d'),s=Math.floor(innerHeight*.7/8),ox=(innerWidth-s*8)/2,oy=(innerHeight-s*8)/2;
  FACE.forEach((r,j)=>[...r].forEach((ch,i)=>{x.fillStyle=FC[ch];x.fillRect(ox+i*s,oy+j*s,s,s);}));
}
function drawCrater(){
  const c=$('crater');c.width=innerWidth;c.height=innerHeight;const x=c.getContext('2d'),B=Math.ceil(innerHeight/18),r=innerHeight*CRATER_R;
  const char=['#1e1a17','#2a241f','#3a332d'],dirt=['#5b3d23','#6f4c2c','#7d5a36','#4a4a4a'];
  for(let j=-1;j<=innerHeight/B+1;j++)for(let i=-1;i<=innerWidth/B+1;i++){
    const d=Math.hypot(i*B+B/2-innerWidth/2,j*B+B/2-innerHeight/2)+(Math.random()-.5)*B*1.6;let col=null;
    if(d<r)col='#000';else if(d<r+B*1.3)col=char[Math.random()*3|0];
    else if(d<r+B*2.8){if(Math.random()<.72)col=dirt[Math.random()*4|0];}
    else if(d<r+B*5&&Math.random()<.14)col=dirt[Math.random()*4|0];
    if(col){x.fillStyle=col;x.fillRect(i*B,j*B,B,B);}
  }
}
// The gift menu shrinks to fit: at most MENU_H of the screen's height and MENU_W of its width
const MENU_H=.8,MENU_W=.5;
function fitMenu(){
  const el=$('menu');if(el.style.display!=='block')return;
  el.style.zoom=1;const h=el.offsetHeight,w=el.offsetWidth;if(!h||!w)return;
  el.style.zoom=Math.min(1,innerHeight*MENU_H/h,innerWidth*MENU_W/w);
}
addEventListener('resize',fitMenu);
if(document.fonts)document.fonts.ready.then(fitMenu);
// DVD bounce: same maths as dvd_pos() in Python, so it moves just like the one on the streamer's screen.
// Drawn every frame from the last update plus the time since, so it glides instead of stepping.
let dvd=null;
function dvdPlace(){
  if(!dvd)return;
  const t=dvd.elapsed+(performance.now()-dvd.at)/1000,bx=p=>{p%=2;return p<1?p:2-p;};
  const px=dvd.x0+DVDSX*t,py=dvd.y0+DVDSY*t,el=$('dvdlogo');
  el.style.transform='translate('+bx(px)*(innerWidth-el.offsetWidth)+'px,'+bx(py)*(innerHeight-el.offsetHeight)+'px)';
  el.style.background=DVDC[(Math.floor(px)+Math.floor(py))%DVDC.length];
}
function dvdFrame(){if(dvd){dvdPlace();requestAnimationFrame(dvdFrame);}}
function renderExtras(s){
  const fx=s.effects;
  $('fakeban').style.display=fx.fakeban?'flex':'none';
  if(fx.fakeban)$('fakeban').querySelector('.by').textContent=fx.fakeban.who?'Banned by: '+fx.fakeban.who:'';
  if(fx.bsod)$('bsodcode').textContent=fx.bsod.code||'TOO_MANY_GIFTS';
  $('bsod').style.display=fx.bsod?'block':'none';
  const a=fx.blink?fx.blink.amount:0;
  $('lidt').style.display=$('lidb').style.display=a>0?'block':'none';
  if(a>0){lid($('lidt'),a,true);lid($('lidb'),a,false);}
  $('lowhp').style.display=fx.lowhp?'block':'none';
  if(fx.lowhp)$('lowhp').style.opacity=.35+.65*fx.lowhp.pulse;
  if(fx.creeper){
    const e=fx.creeper.elapsed,box=$('creeper');
    if(!creeperOn){creeperOn=true;drawFace();drawCrater();}
    box.style.display='block';box.style.background=(e>=FUSE&&e<FUSE+BLAST)?'#fff':'transparent';
    $('face').style.display=e<FUSE?'block':'none';
    $('face').style.filter=(e>FUSE*.45&&Math.floor(e*8)%2)?'brightness(3)':'none';
    $('crater').style.display=e>=FUSE+BLAST?'block':'none';
    $('creeperby').textContent=(e>=FUSE+BLAST&&fx.creeper.who)?fx.creeper.who.toUpperCase()+' WAS HERE':'';
  }else{creeperOn=false;$('creeper').style.display='none';}
  if(fx.dvd){if(!dvd)requestAnimationFrame(dvdFrame);dvd={x0:fx.dvd.x0,y0:fx.dvd.y0,elapsed:fx.dvd.elapsed,at:performance.now()};}
  else dvd=null;
  $('dvd').style.display=dvd?'block':'none';
  dvdPlace();  // also moved on every update, in case the page isn't drawing animation frames
  if(s.wheel){
    if(s.wheel.id!==wheelId){wheelId=s.wheel.id;drawWheel(s.wheel);}
    $('wheelbox').style.display='block';
  }else $('wheelbox').style.display='none';
  const v=s.vote,vb=$('vote');
  if(v){vb.style.display='block';const total=v.counts.reduce((a,b)=>a+b,0)||1;
    const f=v.first||1;vb.innerHTML='<h3><span>'+(v.winner===null?'CHAT VOTE - type '+f+'-'+(f+v.options.length-1):'CHAT PICKED')+'</span><span>'+(v.winner===null?Math.ceil(v.left)+'s':'')+'</span></h3>'
      +v.options.map((o,i)=>'<div class="o'+(v.winner===i?' win':'')+'"><b>'+(f+i)+'</b><span>'+esc(o)+'</span><span>'+v.counts[i]+'</span><div class="bar"><i style="width:'+(v.counts[i]/total*100)+'%"></i></div></div>').join('');
  }else vb.style.display='none';
  const c=s.combo;$('combo').style.display=c?'block':'none';
  if(c){$('combo').querySelector('.s').textContent=c.count+' / '+c.goal;$('combo').querySelector('i').style.width=c.count/c.goal*100+'%';}
  const t=s.top?'<h3>Top chaos senders</h3>'+s.top.map(p=>'<div><span>'+esc(p.who)+'</span><span>'+p.count+'</span></div>').join(''):'';
  if(t!==lastTop){lastTop=t;$('top').innerHTML=t;}
  $('top').style.display=t?'block':'none';
  const m=s.menu?'<div class="mh"><b>FORTNITE CHAOS</b><i>Send a gift. Wreck my game.</i></div>'
    +s.menu.map(g=>'<section style="--c:'+g.color+'"><div class="sh"><h3>'+esc(g.title)+'</h3><span></span></div><div class="g">'
      +g.items.map(i=>'<div class="it'+(i.on?' on':'')+'"><div class="ic">'+(i.icon?'<img src="'+i.icon+'">':esc(i.emoji||''))+'</div>'
        +'<div class="tx"><div class="nm">'+esc(i.name)+'</div>'+(i.desc?'<div class="ds">'+esc(i.desc)+'</div>':'')+'</div>'
        +(i.secs?'<div class="tm">'+i.secs+'</div>':'')+'</div>').join('')+'</div></section>').join('')
    +'<div class="mf">Same effect again = <b>MORE TIME</b></div>':'';
  const showMenu=m?'block':'none',grew=showMenu!==$('menu').style.display||m!==lastMenu;
  if(m!==lastMenu){lastMenu=m;$('menu').innerHTML=m;}
  $('menu').style.display=showMenu;
  if(m&&grew)fitMenu();
}
let ver=null;
// Jumpscare clip from assets/jumpscares: GIFs/PNGs in the <img>, videos in the <video> (muted - the desktop overlay
// plays the sound). A new id means a new jumpscare, so the clip starts again from the beginning.
let scareId=null;
function showScare(j){
  const box=$('scare'),img=box.querySelector('img'),vid=box.querySelector('video');
  if(!j||!j.img){box.classList.remove('clip');img.style.display=vid.style.display='none';if(!j){scareId=null;vid.pause();}return;}
  if(j.id===scareId)return;
  scareId=j.id;box.classList.add('clip');
  const url='/jumpscares/'+encodeURIComponent(j.img)+'?'+j.id;
  if(/[.](webm|mp4)$/i.test(j.img)){img.style.display='none';vid.style.display='block';vid.src=url;vid.currentTime=0;vid.play().catch(()=>{});}
  else{vid.pause();vid.style.display='none';img.style.display='block';img.src=url;}
}
function renderState(s){
  try{
    if(s.v){if(ver===null)ver=s.v;else if(s.v!==ver){location.reload();return;}}
    const fx=s.effects;
    $('blind').style.display=fx.blind?'block':'none';
    $('fog').style.display=fx.fog?'block':'none';
    if(fx.fog)$('fog').style.opacity=Math.min(.85,fx.fog.left/2*.85);
    $('scare').style.display=fx.jumpscare?'flex':'none';
    $('scare').querySelector('.boo').textContent=s.image?'':'BOO!';
    showScare(fx.jumpscare);
    if(fx.jumpscare)$('scare').querySelector('.who').textContent=fx.jumpscare.who?'Jumpscare from '+fx.jumpscare.who:'';
    $('flash').style.display=fx.flashbang?'block':'none';
    if(fx.flashbang)$('flash').style.opacity=fx.flashbang.alpha;
    renderExtras(s);
    $('timers').innerHTML=timerPos==='off'?'':s.timers.map(t=>'<div class="pill"><div class="t"><span>'
      +esc(t.label)+'</span><span class="s">'+Math.ceil(t.left)+'s</span></div><div class="bar"><i style="width:'
      +Math.max(0,Math.min(100,t.left/t.total*100))+'%"></i></div></div>').join('');
    const b=s.banner;
    if(b&&b.id!==bannerId){bannerId=b.id;$('banner').querySelector('.h').textContent=b.head;
      $('banner').querySelector('.d').textContent=b.detail;
      const old=$('banner').querySelector('img');if(old)old.remove();
      if(b.icon){const im=new Image();im.src=b.icon;$('banner').prepend(im);}}
    $('banner').classList.toggle('on',!!b);
  }catch(e){}
}
// Updates are pushed from Fortnite Chaos as they happen. If that stops (or never starts in this browser),
// it falls back to asking 20 times a second, and switches back when pushes resume.
let pushed=false,lastPush=0;
async function poll(){
  if(pushed)return;
  try{renderState(await (await fetch('/overlay/state',{cache:'no-store'})).json());}catch(e){}
  setTimeout(poll,50);
}
try{
  const es=new EventSource('/overlay/events');
  es.onmessage=e=>{lastPush=Date.now();pushed=true;try{renderState(JSON.parse(e.data));}catch(x){}};
}catch(e){}
setInterval(()=>{if(pushed&&Date.now()-lastPush>3500){pushed=false;poll();}},1000);
poll();
</script></body></html>""".replace("HOLE", str(round(BLIND_HOLE * 100))).replace(
    "__SPIN__", str(WHEEL_SPIN)).replace("__FUSE__", str(CREEPER_FUSE)).replace(
    "__BLAST__", str(CREEPER_BLAST)).replace("__CRATER__", str(CREEPER_HOLE)).replace(
    "__BAN_TITLE__", FAKE_BAN_TITLE).replace("__BAN_TEXT__", FAKE_BAN_TEXT).replace(
    "DVDW", str(round(DVD_SIZE * 100))).replace("DVDSX", str(DVD_SPEED[0])).replace(
    "DVDSY", str(DVD_SPEED[1])).replace("DVDC", json.dumps(DVD_COLORS)).replace(
    "__FACE__", json.dumps(CREEPER_FACE)).replace("__FC__", json.dumps(CREEPER_COLORS))
OVERLAY_VERSION = hashlib.md5(OVERLAY_HTML.encode("utf-8")).hexdigest()[:10]  # overlays reload when this changes


def overlay_state():
    image = bool(_find_file("jumpscare.png") or _jumpscare_images())  # disk checks before the lock, not inside it
    with lock:
        now = time.time()
        fx = {}
        for n in SCREEN & set(active):
            fx[n] = {"left": round(active[n] - now, 2)}
            elapsed = totals[n] - (active[n] - now)
            if n == "flashbang":
                fx[n]["alpha"] = round(flash_alpha(active[n] - now, totals[n]), 3)
            elif n == "blink":
                fx[n]["amount"] = round(blink_amount(elapsed), 3)
            elif n == "lowhp":
                fx[n]["pulse"] = round(lowhp_pulse(elapsed), 3)
            elif n == "creeper":
                fx[n]["elapsed"] = round(elapsed, 3)
            elif n == "dvd":
                fx[n].update(elapsed=round(elapsed, 3), x0=data[n]["x0"], y0=data[n]["y0"])
            if n == "jumpscare":
                fx[n]["img"] = (data.get(n) or {}).get("img")
                fx[n]["id"] = (data.get(n) or {}).get("id")
            if n in NAMED_EFFECTS:
                fx[n]["who"] = (data.get(n) or {}).get("who", "")
                if n == "bsod":
                    fx[n]["code"] = _stop_code(fx[n]["who"])
        timers = [{"label": EFFECT_NAMES[n], "left": round(active[n] - now, 1), "total": totals[n]}
                  for n in sorted((CONTROL | MOVES | TIMED_SCREEN) & set(active), key=lambda n: active[n])]
        banner = None
        if now < stream_banner["until"]:
            banner = {k: stream_banner[k] for k in ("id", "head", "detail", "icon")}
        spin = None
        if now < wheel["until"]:
            spin = {k: wheel[k] for k in ("id", "names", "pick")}
        recent = [t for t in combo["times"] if now - t < COMBO_WINDOW]
        streak = {"count": len(recent), "goal": COMBO_GOAL} if recent else None
        if now >= top_show["next"]:
            top_show["next"] = now + random.uniform(*TOP_SENDER_EVERY)
            if senders:
                top_show["until"] = now + TOP_SENDER_SECONDS
        top = None
        if now < top_show["until"]:
            best = sorted(senders.items(), key=lambda p: -p[1])[:TOP_SENDER_COUNT]
            top = [{"who": w, "count": c} for w, c in best]
        every_menu = _minutes("menu_every_minutes", 5)
        if every_menu and now >= menu_show["next"]:
            if menu_show["next"]:  # not on the very first look, so it doesn't pop up the moment Chaos starts
                menu_show["until"] = now + MENU_SHOW_SECONDS
            menu_show["next"] = now + every_menu * 60
        voting = None
        if now < vote["until"] or now < vote["show_until"]:
            voting = {"id": vote["id"], "options": [SHORT_NAMES.get(o, o) for o in vote["options"]], "counts": _vote_counts(),
                      "left": max(0.0, round(vote["until"] - now, 1)), "winner": vote["winner"], "first": vote["first"]}
        menu_list = None
        if menu["on"] or now < menu_show["until"]:
            menu_list = [{"title": title, "color": GROUP_COLORS[i % len(GROUP_COLORS)], "items": [
                {"name": _menu_name(n), "on": n in active, "emoji": MENU_INFO.get(n, ("", ""))[0],
                 "desc": MENU_INFO.get(n, ("", ""))[1], "secs": _menu_secs(n),
                 "icon": _gift_icon(GIFT_ICONS[n]) if n in GIFT_ICONS else None} for n in names]}
                for i, (title, names) in enumerate(MENU_GROUPS)]
        return {"effects": fx, "timers": timers, "banner": banner, "image": image,
                "wheel": spin, "combo": streak, "top": top, "menu": menu_list,
                "vote": voting, "v": OVERLAY_VERSION}


MENU_GROUPS = [
    ("Controls", CONTROL_LIST),
    ("Aim + map", MOVE_LIST + ["emote"]),
    ("Screen", SCREEN_LIST),
    ("Specials", ["random", "chaos"]),
]
GROUP_COLORS = ["#ff3b5c", "#ffb020", "#3fd0ff", "#9b6bff"]  # gift menu sections, in order (red, gold, blue, purple)
# Emoji + one-line description for the gift menu and the test panel
MENU_INFO = {
    "invert": ("🔄", "W/S and A/D swapped"), "rotate": ("🌀", "WASD all moved round"),
    "jumpswap": ("🦘", "jump/crouch swapped"), "noscope": ("🚫", "can't aim down sights"),
    "invertmouse": ("🙃", "up is down"), "sensitivity": ("🎰", "3x faster or 3x slower"),
    "lookdown": ("⬇️", "stare at the floor"), "lookup": ("⬆️", "stare at the sky"),
    "spin": ("🔁", "keeps spinning round"), "mapspam": ("🗺️", "map keeps popping open"),
    "emote": ("💃", "mid-fight dance break"),
    "blind": ("🕶️", "tiny circle of vision"), "fog": ("🌫️", "white haze"),
    "jumpscare": ("😱", "you'll hear it"), "flashbang": ("💥", "white screen + ringing ears"),
    "fakeban": ("⛔", "a very real-looking ban"), "bsod": ("💻", "my PC \"crashes\""),
    "blink": ("😴", "eyes keep closing"), "lowhp": ("💓", "heartbeat + red edges"),
    "creeper": ("🧨", "hiss... BOOM"),
    "dvd": ("📀", "bouncing logo in the way"),
    "random": ("🎁", "random effect"), "chaos": ("🔥", "two effects at once"),
    "wheel": ("🎡", "spin for a random effect"),
    "menu": ("📋", "show or hide the gift menu"), "topsender": ("🏆", "show top senders now"),
    "vote": ("🗳️", "start a chat vote now"), "chat?user=Test&text=1": ("💬", "test chat: vote 1"),
}
MENU_NAMES = {"emote": "Forced emote", "random": "Mystery gift",
              "chaos": "Chaos mode", "wheel": "Spin the wheel"}
NO_TIMER = INSTANT | SILENT | {"random", "wheel", "creeper"}  # one-offs: no seconds badge


def _menu_name(n):
    return MENU_NAMES.get(n) or SHORT_NAMES.get(n) or PANEL_LABELS.get(n, n)


def _menu_secs(n):
    """The seconds badge for the gift menu, e.g. "30s" (the longest it can run), or None."""
    if n in NO_TIMER:
        return None
    s = SECONDS.get(n, DEFAULT_SECONDS)
    return f"{round(max(s) if isinstance(s, tuple) else s)}s"


PANEL_GROUPS = [
    ("Controls", CONTROL_LIST),
    ("Aim + map", MOVE_LIST),
    ("One-offs", ["emote"]),
    ("Screen", SCREEN_LIST),
    ("Specials", ["random", "wheel", "chaos"]),
    ("Overlay", ["menu", "topsender"]),
    ("Chat vote", ["vote", "chat?user=Test&text=1"]),
]
PANEL_LABELS = dict(EFFECT_NAMES, random="Random chaos", wheel="Spin the wheel", chaos="Two at once",
                    menu="Show or hide gift menu",
                    topsender="Show top senders now", vote="Start a chat vote now",
                    **{"chat?user=Test&text=1": "Test chat: vote 1"})
PANEL_COLORS = {"Controls": "#ff3b5c", "Aim + map": "#ffb020", "One-offs": "#ffb020", "Screen": "#3fd0ff",
                "Specials": "#9b6bff", "Overlay": "#3ecf8e", "Chat vote": "#3ecf8e"}

PANEL_HTML = '''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fortnite Chaos panel</title>
<style>
@font-face{font-family:Lucky;src:url(/font.ttf)}
:root{color-scheme:dark;--bg1:#130a2e;--bg2:#2a0f4f;--card:rgba(255,255,255,.07);--line:rgba(255,255,255,.12);--text:#fff;--muted:#c9c2e6;
  --accent:#ff3b5c;--gold:#ffd84d;--ok:#3ecf8e;--lucky:Lucky,Impact,'Segoe UI',sans-serif}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;color:var(--text);font:15px/1.4 'Segoe UI',Arial,sans-serif;
  background:radial-gradient(900px 600px at 90% -10%,rgba(255,59,92,.28),transparent 60%),radial-gradient(800px 700px at -10% 40%,rgba(63,208,255,.14),transparent 60%),
  radial-gradient(900px 700px at 100% 100%,rgba(155,107,255,.26),transparent 60%),linear-gradient(170deg,var(--bg1),var(--bg2)) fixed}
main{max-width:940px;margin:0 auto;padding:28px 16px 48px}
header{text-align:center;margin-bottom:18px}
h1{margin:0;font:400 clamp(40px,9vw,64px)/.95 var(--lucky);letter-spacing:2px;background:linear-gradient(180deg,#fff 35%,var(--gold));
  -webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 0 #6b1fd1) drop-shadow(0 8px 14px rgba(0,0,0,.5))}
p.sub{margin:10px 0 0;color:var(--muted);font-weight:600}
.bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;margin-bottom:14px}
.bar label{color:var(--muted);font-weight:600}
input{width:96px;padding:10px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--text);font:inherit}
input:focus{outline:2px solid var(--gold);outline-offset:1px}
.sh{display:flex;align-items:center;gap:12px;margin:26px 0 10px}
h2{margin:0;font:400 24px var(--lucky);letter-spacing:1.2px;text-transform:uppercase;color:var(--c)}
.sh span{flex:1;height:3px;border-radius:3px;background:linear-gradient(90deg,var(--c),transparent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}
button{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:14px;border:1px solid var(--line);border-left:5px solid var(--c,var(--accent));
  background:var(--card);color:var(--text);font:inherit;cursor:pointer;text-align:left;transition:background .15s,transform .1s,box-shadow .15s}
button:hover{background:rgba(255,255,255,.13);box-shadow:0 0 0 1px var(--c,var(--accent)),0 0 14px -2px var(--c,var(--accent))}
button:active{transform:translateY(1px) scale(.99)}
button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.ic{flex:none;width:38px;height:38px;border-radius:10px;display:grid;place-items:center;font-size:21px;background:rgba(255,255,255,.08)}
.tx{min-width:0}.tx b{display:block;font:400 18px/1.1 var(--lucky);letter-spacing:.5px}
button small{display:block;color:var(--muted);font-size:12.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
button small code{display:block;color:rgba(255,255,255,.45);font-size:11.5px}
button.off{border:0;background:linear-gradient(180deg,#ff5573,#e0263f);color:#fff;font:400 18px var(--lucky);letter-spacing:.8px;padding:12px 18px;
  box-shadow:0 4px 0 #8f1328,0 8px 18px rgba(255,59,92,.35)}
button.off:hover{box-shadow:0 4px 0 #8f1328,0 8px 24px rgba(255,59,92,.6)}
#status{padding:12px 16px;border-radius:14px;background:var(--card);border:1px solid var(--line);min-height:48px;text-align:center;font-weight:600}
#status b{color:var(--ok)}#status .none{color:var(--muted)}
.legend{display:none}
button.fs{border-left-width:1px;padding:10px 14px;font-weight:700;white-space:nowrap}
:fullscreen button.fs,:-webkit-full-screen button.fs{display:none}
#xfs{display:none}  /* the exit button swaps in for the fullscreen one */
:fullscreen #xfs{display:flex}
:-webkit-full-screen #xfs{display:flex}
/* Discord jumpscares: who has used them today, with their profile pictures, down the left side */
.app{display:flex;min-height:100vh}
.app>main{flex:1;min-width:0}
aside{flex:none;width:250px;height:100vh;position:sticky;top:0;display:flex;flex-direction:column;gap:10px;padding:18px 12px;
  background:rgba(0,0,0,.22);border-right:1px solid var(--line)}
.sideh{display:flex;align-items:center;gap:8px}
aside h3{flex:1;margin:0;font:400 24px/1 var(--lucky);letter-spacing:1px;color:var(--gold)}
aside .n{min-width:26px;padding:2px 8px;border-radius:99px;background:var(--accent);font-weight:700;font-size:13px;text-align:center}
aside .hint{margin:0;color:var(--muted);font-size:12.5px;font-weight:600}
#jslist{flex:1;min-height:0;display:flex;flex-direction:column;gap:6px;overflow:auto}
.who{display:flex;align-items:center;gap:9px;padding:7px 9px;border-radius:12px;background:var(--card);border:1px solid var(--line)}
.av{flex:none;position:relative;width:36px;height:36px;border-radius:50%;overflow:hidden;display:grid;place-items:center;
  background:#5865f2;font-weight:700;font-size:16px}
.av::before{content:attr(data-i)}  /* the first letter, under the picture, in case Discord's picture can't load */
.av img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.wt{flex:1;min-width:0}
.who b{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pips{display:flex;align-items:center;gap:4px;margin-top:3px}.pips i{width:10px;height:10px;border-radius:50%;background:var(--accent)}
.pips i.left{background:rgba(255,255,255,.18)}
.who small{margin-left:auto;padding-left:6px;color:var(--muted);font-weight:700;font-size:12px;white-space:nowrap}
.who.out{opacity:.7}.who.out small{color:var(--accent)}
.empty{color:var(--muted);text-align:center;padding:14px}
.tog{display:flex;align-items:center;gap:8px;color:var(--muted);font-weight:600;font-size:12.5px;cursor:pointer}
.tog input{flex:none;width:20px;height:20px;padding:0;accent-color:var(--accent)}
aside button.off{justify-content:center;font-size:16px;padding:11px 12px}
/* Phones: the list goes along the top instead */
@media (max-width:640px){
  .app{flex-direction:column}
  aside{width:auto;height:auto;max-height:34vh;position:static;border-right:0;border-bottom:1px solid var(--line);padding:10px}
}
/* Tablets (any touch screen) and short windows: everything fits on one screen, no scrolling. The top is one row,
   and the buttons share whatever height is left, in colour-coded columns instead of headed sections. */
@media (max-height:900px),(max-width:1100px),(pointer:coarse){
  /* 100% not 100vh: on phones and tablets 100vh is the height *without* the browser's toolbar, so it overflows */
  html,body{height:100%;min-height:0;overflow:hidden}
  .app{height:100%;min-height:0}
  aside{width:clamp(190px,22vw,250px);height:100%;padding:10px;gap:8px}
  aside h3{font-size:20px}
  main{max-width:none;height:100%;display:flex;flex-direction:column;gap:8px;padding:8px 10px}
  .top{display:flex;align-items:center;gap:10px;flex:none}
  header{margin:0;flex:none}
  h1{font-size:26px;line-height:.9;letter-spacing:1px;filter:drop-shadow(0 2px 0 #6b1fd1)}
  p.sub,.sh{display:none}
  .bar{margin:0;flex-wrap:nowrap;gap:6px}
  .bar label{position:absolute;left:-9999px}  /* the box's placeholder says it instead */
  input{width:82px;padding:6px 8px}
  button.off{padding:8px 12px;font-size:15px;white-space:nowrap}
  button.fs{padding:7px 10px;font-size:13px}
  #status{flex:1;min-width:0;min-height:0;padding:7px 12px;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left}
  .legend{display:grid;grid-template-columns:auto auto auto;gap:3px 8px;flex:none;font:11px/1 'Segoe UI',Arial,sans-serif;font-weight:700;color:var(--muted)}
  .legend i{display:inline-block;width:9px;height:9px;border-radius:3px;margin-right:4px;vertical-align:-1px}
  .groups{flex:1;min-height:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));
    grid-auto-rows:minmax(0,1fr);gap:7px}
  .grid{display:contents}
  .groups button{padding:4px 12px;border-radius:12px;border-left-width:6px;min-height:0;overflow:hidden}
  .ic{display:none}  /* room for the words, and older tablets show some of these emoji as empty boxes */
  .tx b,.groups button small{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;white-space:normal}
  /* the words grow with the screen, so a big tablet gets big, easy-to-read buttons */
  .tx b{font-size:clamp(15px,2.3vmin,22px);line-height:1.05}
  .groups button small{font-size:clamp(11.5px,1.6vmin,15px);line-height:1.2;margin-top:2px}
  button small code{display:none}
}
@media (max-width:640px){  /* phones: the list along the top, and the top row wraps instead of running off the side */
  html,body{height:100%;min-height:0;overflow:hidden}
  aside{width:auto;height:auto;max-height:30%;flex:none}
  .app>main{flex:1;min-height:0}
  .groups{overflow:auto;grid-auto-rows:minmax(58px,1fr)}  /* too many for one phone screen, so these scroll */
}
@media (max-width:900px){  /* portrait tablets and phones: the top row wraps instead of running off the side */
  .top{flex-wrap:wrap}.bar{flex-wrap:wrap}.legend{display:none}
  #status{flex-basis:100%}
}
/* Touch screens: no GPU-heavy effects. Tablets left on the panel for hours froze; big blurred gradients on a
   fixed background, drop-shadow filters and glowing hover shadows (which stick after a tap) are the heavy parts. */
@media (pointer:coarse),(hover:none){
  body{background:linear-gradient(170deg,var(--bg1),var(--bg2))}
  h1{filter:none;text-shadow:none}
  button,button:hover{transition:none;box-shadow:none}
  button:hover{background:var(--card)}
  button:active{background:rgba(255,255,255,.16)}
  button.off,button.off:hover{box-shadow:0 3px 0 #8f1328}
}
/* the tap-twice confirm on the reset button */
button.off.sure{background:linear-gradient(180deg,#ffd84d,#e0a800);color:#2a0f4f;box-shadow:0 3px 0 #8a6400}
</style></head><body><div class="app">
<aside><div class="sideh"><h3>&#x1F47B; Jumpscares</h3><span class="n" id="jsn" title="Discord jumpscares used today">0</span></div>
<p class="hint" id="jshint">Discord, used today. Everyone gets more at midnight.</p>
<div id="jslist"><div class="empty">No jumpscares yet today</div></div>
<label class="tog"><input type="checkbox" id="jsann" onchange="setAnnounce(this.checked)"> Post &ldquo;Jumpscares Reset @everyone&rdquo; in Discord when I reset</label>
<button class="off" id="jsreset" onclick="resetJs()">Reset everyone</button>
</aside><main>
<div class="top">
<header><h1>FORTNITE<br>CHAOS</h1><p class="sub">Test any effect without TikFinity. F8 still works as the panic key.</p></header>
<div class="bar"><label for="secs">Seconds</label><input id="secs" type="number" min="1" placeholder="Seconds">
<button class="off" onclick="go('off')">Turn everything off</button>
<button class="fs" id="fs" onclick="fullscreen()" title="Hide the browser bars">&#x26F6; Fullscreen</button>
<button class="fs" id="xfs" onclick="exitFullscreen()" title="Show the browser bars again">&#x2715; Exit fullscreen</button></div>
<div id="status"><span class="none">Connecting...</span></div>
LEGEND
</div>
<div class="groups">GROUPS</div>
</main></div><script>
// Every request gives up after 3s, so a hung or restarted Fortnite Chaos can never leave the panel stuck:
// it keeps retrying on its own and picks up again the moment Chaos answers.
function get(path){
  const c=new AbortController(),t=setTimeout(()=>c.abort(),3000);
  return fetch(path,{cache:'no-store',signal:c.signal}).finally(()=>clearTimeout(t));
}
async function go(name){
  const s=document.getElementById('secs').value;
  const q=new URLSearchParams({user:'Test panel'});if(s&&name!=='off')q.set('seconds',s);
  try{await get('/'+name+(name.includes('?')?'&':'?')+q)}catch(e){}
  status();
}
let fails=0,busy=false,next=0,lastStatus='';
function setStatus(h){if(h!==lastStatus){lastStatus=h;document.getElementById('status').innerHTML=h;}}  // only touch the page when it changed
// One check at a time, each scheduled after the last one finishes, so slow answers can't pile up. Paused while the
// tablet's screen is off or the tab is hidden, and slower while Fortnite Chaos isn't answering (up to every 10s),
// so a tablet left on the panel all night isn't hammering the network.
function schedule(ms){clearTimeout(next);if(!document.hidden)next=setTimeout(status,ms);}
async function status(){
  if(busy)return;busy=true;
  try{
    const s=await (await get('/status')).json();
    fails=0;
    const parts=Object.entries(s.active).map(([n,l])=>'<b>'+n+'</b> '+l+'s');
    setStatus(parts.length?'Running: '+parts.join(' &middot; '):'<span class="none">Nothing running</span>');
    if(s.jumpscares)showJs(s.jumpscares);
  }catch(e){
    fails++;
    setStatus('<span class="none">'+(fails<3?'Reconnecting...':'Fortnite Chaos is not answering - still trying')+'</span>');
  }
  busy=false;
  schedule(fails?Math.min(10000,1000*2**Math.min(fails,4)):1000);
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)clearTimeout(next);else status();});
// Discord jumpscare counter: who has used how many today, plus the reset button and the @everyone toggle
const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');  // names come from Discord, so never as HTML
let jsKey='';
function showJs(j){
  document.getElementById('jsn').textContent=j.people.reduce((a,p)=>a+p.used,0);
  const ann=document.getElementById('jsann');if(document.activeElement!==ann)ann.checked=j.announce;
  const key=JSON.stringify(j.people);if(key===jsKey)return;jsKey=key;
  document.getElementById('jslist').innerHTML=j.people.length?j.people.map(p=>
    '<div class="who'+(p.left?'':' out')+'"><span class="av" data-i="'+esc((Array.from(p.name.trim())[0]||'?').toUpperCase())+'">'+
    (p.avatar?'<img src="'+esc(p.avatar)+'" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">':'')+
    '</span><div class="wt"><b>'+esc(p.name)+'</b><span class="pips">'+
    '<i></i>'.repeat(Math.min(p.used,j.max))+'<i class="left"></i>'.repeat(p.left)+'<small>'+
    (p.left?p.left+' left':'all used')+'</small></span></div></div>').join(''):'<div class="empty">No jumpscares yet today</div>';
  if(!jsSaid)document.getElementById('jshint').textContent='Discord, used today, '+j.max+' each. Everyone gets more at midnight.';
}
let jsSaid=false;  // true for a few seconds after a reset, so the "Reset." message stays up
async function post(path){
  const c=new AbortController(),t=setTimeout(()=>c.abort(),3000);
  try{return await (await fetch(path,{method:'POST',cache:'no-store',signal:c.signal})).json()}catch(e){return null}finally{clearTimeout(t)}
}
// Tap twice to reset, instead of a confirm() popup: popups block the whole page, and on a fullscreen tablet
// they can open hidden behind it, leaving the panel frozen.
let sureTimer=0;
async function resetJs(){
  const b=document.getElementById('jsreset'),ann=document.getElementById('jsann').checked;
  if(!b.classList.contains('sure')){
    b.classList.add('sure');b.textContent=ann?'Tap again - posts @everyone':'Tap again to reset';
    clearTimeout(sureTimer);sureTimer=setTimeout(()=>{b.classList.remove('sure');b.textContent='Reset everyone';},4000);
    return;
  }
  clearTimeout(sureTimer);b.classList.remove('sure');b.textContent='Reset everyone';
  const r=await post('/jumpscares/reset?user=Test+panel');
  document.getElementById('jshint').textContent=!r?'Fortnite Chaos is not answering - try again':
    r.announced?'Reset. Posted in Discord.':'Reset. Nothing posted in Discord.';
  jsSaid=true;setTimeout(()=>{jsSaid=false;jsKey='';},6000);
  jsKey='';status();
}
async function setAnnounce(on){await post('/jumpscares/announce?on='+(on?1:0));status();}
function fullscreen(){  // browsers only allow this from a tap, so it's a button
  const d=document.documentElement,f=d.requestFullscreen||d.webkitRequestFullscreen;
  const p=f&&f.call(d);if(p&&p.catch)p.catch(()=>{});
}
function exitFullscreen(){
  const f=document.exitFullscreen||document.webkitExitFullscreen;
  const p=f&&f.call(document);if(p&&p.catch)p.catch(()=>{});
}
if(!(document.documentElement.requestFullscreen||document.documentElement.webkitRequestFullscreen))
  document.getElementById('fs').style.display='none';
status();
</script></body></html>'''.replace("GROUPS", "".join(
    "<div class='sh' style='--c:%s'><h2>%s</h2><span></span></div><div class='grid' style='--c:%s'>%s</div>" % (
        PANEL_COLORS.get(title, "#9b6bff"), title, PANEL_COLORS.get(title, "#9b6bff"), "".join(
            "<button onclick=\"go('%s')\"><span class='ic'>%s</span><span class='tx'><b>%s</b><small>%s <code>/%s</code></small></span></button>"
            % (n, MENU_INFO.get(n, ("", ""))[0], _menu_name(n), MENU_INFO.get(n, ("", ""))[1], n.split("?")[0])
            for n in names)) for title, names in PANEL_GROUPS)).replace("LEGEND", "<div class='legend'>%s</div>" % "".join(
    "<span><i style='background:%s'></i>%s</span>" % (c, t) for t, c in
    (("Controls", PANEL_COLORS["Controls"]), ("Aim", PANEL_COLORS["Aim + map"]), ("Screen", PANEL_COLORS["Screen"]),
     ("Specials", PANEL_COLORS["Specials"]), ("Overlay/chat", PANEL_COLORS["Overlay"]))))


# ---------------- webhook server ----------------
def _find(obj, key):
    """Find the first string/number stored under `key` anywhere inside parsed JSON."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() == key:
                if isinstance(v, (str, int, float)):
                    return str(v)
                if isinstance(v, dict) and isinstance(v.get("name"), str):
                    return v["name"]
        for v in obj.values():
            r = _find(v, key)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = _find(v, key)
            if r:
                return r
    return None


def _parse(body):
    """A webhook's JSON body, or None if it has none."""
    try:
        return json.loads(body.decode("utf-8", "ignore")) if body else None
    except ValueError:
        return None


def _first(data, keys):
    """The first of these keys found in the parsed body, or None."""
    return next((r for r in (_find(data, k) for k in keys) if r), None)


def _from_body(body):
    data = _parse(body)
    if data is None:
        return None, None
    # BetterTok's "username" is the creator's handle, so the viewer's own fields come first
    who = _first(data, ("nickname", "displayname", "display_name", "viewer_username", "uniqueid", "username", "user"))
    gift = _first(data, ("giftname", "gift_name", "gift"))
    return who, gift


def _viewer_names(body, who):
    """The viewer's id, @handle and names in a webhook body, for spotting the same viewer twice.
    Not "username": in BetterTok's events that's the creator's own handle, the same for every viewer."""
    parsed = _parse(body)
    names = [who] + [_find(parsed, k) for k in ("viewer_id", "viewer_username", "display_name", "nickname",
                                                "displayname", "uniqueid")]
    creator = _creator_handle(parsed)
    return [n for n in names if n and str(n).strip().lower() != creator]


def _viewer_handles(body):
    """Only the viewer's unique id / @handle in a webhook body - never a display name or nickname."""
    parsed = _parse(body)
    handles = [_find(parsed, k) for k in ("viewer_id", "viewer_username", "uniqueid")]
    if not _creator_handle(parsed):  # a BetterTok action webhook: "username" is the viewer's @handle
        handles.append(_find(parsed, "username"))
    return [h for h in handles if h and str(h).strip()]


def _is_test_viewer(body):
    """True if a webhook body is one of BetterTok's test buttons (its exact made-up @handle)."""
    parsed = _parse(body)
    if _find(parsed, "viewer_username") or _find(parsed, "viewer_id"):
        return False  # the live-feed shape: BetterTok never sends tests this way
    return str(_find(parsed, "username") or "").strip() in TEST_HANDLES


def _looks_like_follow(body):
    """True if a webhook body says it's a follow (its type/event names one)."""
    parsed = _parse(body)
    kind = " ".join(str(_find(parsed, k) or "") for k in ("type", "event", "event_type", "eventtype", "trigger"))
    return "follow" in kind.lower()


def _creator_handle(parsed):
    """The creator's @handle in a parsed BetterTok webhook body (lower case), or ""."""
    if not (_find(parsed, "viewer_username") or _find(parsed, "viewer_id")):  # not BetterTok's shape: username is the viewer
        return ""
    return str(_find(parsed, "username") or "").strip().lower()


OTHER_ROUTES = ["off", "status", "menu", "topsender", "chat", "vote", "follow", "jumpscares", "party",
                "command/jumpscare"]  # routes that don't fire an effect
ROUTES = sorted(RANDOM_POOL) + ["random", "wheel", "chaos"] + OTHER_ROUTES
ACTIVATE_ROUTES = set(ROUTES) - set(OTHER_ROUTES)
# Routes with Discord names in them, or that can post @everyone in Discord. Only the panel (same address),
# scripts and tools that aren't a web page get these: other websites open in your browser can't call or read
# them, and no CORS headers go out on them. The effect routes stay open to web pages, as TikFinity needs.
PRIVATE_ROUTES = {"status", "jumpscares", "jumpscares/reset", "jumpscares/announce", "hooks/test"}


# Files the overlay and panel load: address -> (file name, type, what to say if it's missing)
ASSET_FILES = {
    "font.ttf": ("LuckiestGuy-Regular.ttf", "font/ttf", "no LuckiestGuy-Regular.ttf"),  # gift menu and panel headings
    "fakeban_bg.png": ("fakeban_bg.png", "image/png", "no fakeban_bg.png"),
    "jumpscare.png": ("jumpscare.png", "image/png", "put jumpscare.png next to fortnite_chaos.py"),
}


class ExclusiveServer(ThreadingHTTPServer):
    """A server that owns its port outright. Python's HTTP server normally sets SO_REUSEADDR, which on Windows
    lets a second copy open the same port without an error, so "already running" was never caught and two
    copies fought over the webhooks. Exclusive use makes the second copy's bind fail, as main() expects."""
    allow_reuse_address = False
    daemon_threads = True

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


class ChaosServer(ExclusiveServer):
    request_queue_size = 64  # the default 5 could refuse the panel while overlays and webhooks connect at once

    def verify_request(self, request, client_address):
        # It listens on the home network so the test panel opens on a tablet, but only this PC and devices on
        # the same home network get in: anything from the internet side is dropped before it's read.
        try:
            ip = ipaddress.ip_address(client_address[0])
        except ValueError:
            return False
        return ip.is_loopback or ip.is_private


class MIB_IPADDRROW(ctypes.Structure):
    _fields_ = [("dwAddr", wt.DWORD), ("dwIndex", wt.DWORD), ("dwMask", wt.DWORD), ("dwBCastAddr", wt.DWORD),
                ("dwReasmSize", wt.DWORD), ("unused1", wt.USHORT), ("wType", wt.USHORT)]


class MIB_IFROW(ctypes.Structure):
    _fields_ = [("wszName", ctypes.c_wchar * 256), ("dwIndex", wt.DWORD), ("dwType", wt.DWORD),
                ("dwMtu", wt.DWORD), ("dwSpeed", wt.DWORD), ("dwPhysAddrLen", wt.DWORD), ("bPhysAddr", ctypes.c_ubyte * 8)]
    _fields_ += [(n, wt.DWORD) for n in (
        "dwAdminStatus", "dwOperStatus", "dwLastChange", "dwInOctets", "dwInUcastPkts", "dwInNUcastPkts",
        "dwInDiscards", "dwInErrors", "dwInUnknownProtos", "dwOutOctets", "dwOutUcastPkts", "dwOutNUcastPkts",
        "dwOutDiscards", "dwOutErrors", "dwOutQLen", "dwDescrLen")]
    _fields_ += [("bDescr", ctypes.c_char * 256)]


VIRTUAL_ADAPTER_WORDS = ("vpn", "tap-", "tap ", "tun", "wireguard", "wintun", "virtual", "hyper-v", "vethernet",
                         "vmware", "virtualbox", "loopback", "zerotier", "tailscale", "hamachi", "openvpn")


def _virtual_ips():
    """The addresses on VPN and virtual adapters (a tablet on your Wi-Fi can't reach those)."""
    out = set()
    try:
        ip = ctypes.WinDLL("iphlpapi")
        size = wt.ULONG(0)
        ip.GetIpAddrTable(None, ctypes.byref(size), False)
        buf = ctypes.create_string_buffer(size.value)
        if ip.GetIpAddrTable(buf, ctypes.byref(size), False):
            return out
        count = ctypes.cast(buf, ctypes.POINTER(wt.DWORD))[0]
        rows = ctypes.cast(ctypes.addressof(buf) + 4, ctypes.POINTER(MIB_IPADDRROW))
        for i in range(count):
            row = MIB_IFROW(dwIndex=rows[i].dwIndex)
            if ip.GetIfEntry(ctypes.byref(row)):
                continue
            descr = row.bDescr[:row.dwDescrLen].decode("utf-8", "ignore").lower()
            if row.dwType in (23, 53, 131) or any(w in descr for w in VIRTUAL_ADAPTER_WORDS):  # PPP, virtual, tunnel
                out.add(socket.inet_ntoa(struct.pack("<I", rows[i].dwAddr)))
    except (OSError, AttributeError, ValueError):
        pass
    return out


def lan_ips():
    """This PC's home-network addresses (like 192.168.1.20), the likeliest Wi-Fi one first. A VPN or a virtual
    adapter (Hyper-V, WSL, VirtualBox) adds addresses a tablet can't reach, so all of them are listed."""
    found, route = [], None
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # picks the route out; nothing is sent
            route = s.getsockname()[0]
            found.append(route)
    except OSError:
        pass
    try:
        found += [a[4][0] for a in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)]
    except OSError:
        pass
    ips = []
    for ip in found:
        try:
            a = ipaddress.ip_address(ip)
        except ValueError:
            continue
        if a.is_private and not (a.is_loopback or a.is_link_local) and ip not in ips:
            ips.append(ip)
    # Order: real adapters before VPN and virtual ones, 192.168 first (home routers almost always), then the
    # one the PC's traffic goes out of, and addresses ending in .1 last: that's the router's own number, so on a
    # PC it's a virtual adapter (VirtualBox 192.168.56.1, VMware, Hyper-V)
    virtual = _virtual_ips()
    return sorted(ips, key=lambda ip: (ip in virtual, ip.endswith(".1"), not ip.startswith("192.168."), ip != route))


def _local_host(host):
    """True if a request's Host header names this PC or the home network: 127.0.0.1, localhost, a home-network
    address or this PC's name. Anything else is a website's domain pointed at us (DNS rebinding)."""
    host = (host or "").strip().lower()
    host = host.rsplit(":", 1)[0] if host.count(":") == 1 or host.startswith("[") else host  # drop the port
    host = host.strip("[]")
    pc = socket.gethostname().lower()
    if host in ("localhost", pc, pc + ".local", pc + ".lan"):
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return ip.is_loopback or ip.is_private


class Handler(BaseHTTPRequestHandler):
    timeout = 20  # a client that stops sending or reading mid-request frees its thread instead of hanging forever
    private = False  # set per request: a PRIVATE_ROUTES reply goes out without CORS headers

    def log_message(self, *a):
        pass

    def _same_site(self):
        """True if this request is from the panel itself, or from something that isn't a web page (a .bat,
        curl, Stream Doctor). False if another website in a browser sent it."""
        host = self.headers.get("Host")
        if host and not _local_host(host):  # no Host at all: an old tool, not a browser (browsers always send it)
            return False
        site = (self.headers.get("Sec-Fetch-Site") or "").lower()
        if site and site not in ("same-origin", "none"):
            return False
        origin = self.headers.get("Origin")
        return not origin or origin.lower() == "http://" + (self.headers.get("Host") or "").lower()

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        if not self.private:
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Content-Length", str(len(body)))  # LIVE Studio's Link source was only reliable with this
        self.end_headers()
        self.wfile.write(body)

    def _reply(self, code, body):
        self._send(code, json.dumps(body).encode(), "application/json")

    def do_GET(self):
        u = urlparse(self.path)
        name = u.path.strip("/").lower()
        self.private = name in PRIVATE_ROUTES
        if self.private and not self._same_site():
            log(f"{time.strftime('%H:%M:%S')} - blocked /{name} from another website "
                f"({self.headers.get('Origin') or self.headers.get('Host') or 'unknown'})")
            return self._reply(403, {"error": "only the test panel can use this"})
        if name in ("overlay", "overlay.html"):  # LIVE Studio only accepts links that end like a file/domain
            return self._send(200, OVERLAY_HTML.encode(), "text/html")
        if name in ("panel", "panel.html"):
            return self._send(200, PANEL_HTML.encode(), "text/html")
        if name == "overlay/state":
            return self._reply(200, overlay_state())
        if name == "overlay/events":
            return self._push_overlay()
        if name.startswith("gifts/") and name.endswith(".png"):
            file = _gift_files.get(name[6:-4])  # only the pictures found in the folder, nothing else
            if not file:
                return self._reply(404, {"error": "no such gift picture"})
            with open(os.path.join(GIFTS_DIR, file), "rb") as f:
                return self._send(200, f.read(), "image/png")
        if name.startswith("jumpscares/") and name not in PRIVATE_ROUTES:  # not /jumpscares/reset or /announce
            want = unquote(name[11:])  # the path arrives lower-cased
            file = next((f for f in _jumpscare_images() if f.lower() == want), None)
            if not file:  # only pictures in the folder, nothing else
                return self._reply(404, {"error": "no such jumpscare picture"})
            with open(os.path.join(JUMPSCARE_DIR, file), "rb") as f:
                return self._send(200, f.read(), JUMPSCARE_TYPES[os.path.splitext(file)[1].lower()])
        if name in ASSET_FILES:
            file, ctype, missing = ASSET_FILES[name]
            path = _find_file(file)
            if not path:
                return self._reply(404, {"error": missing})
            with open(path, "rb") as f:
                return self._send(200, f.read(), ctype)
        q = parse_qs(u.query)
        secs = None
        try:
            secs = float(q["seconds"][0])
        except Exception:
            pass
        who = (q.get("user") or q.get("nickname") or q.get("who") or [""])[0]
        gift = (q.get("gift") or [""])[0]
        body = getattr(self, "body", b"")
        if body:
            log("  webhook body: " + body.decode("utf-8", "ignore")[:300])
            b_who, b_gift = _from_body(body)
            who, gift = who or b_who, gift or b_gift
        if name == "off":
            clear("webhook")
            self._reply(200, {"ok": True})
        elif name == "menu":
            show = (q.get("show") or [""])[0]
            with lock:
                menu["on"] = show == "1" if show in ("0", "1") else not menu["on"]
                on = menu["on"]
            self._reply(200, {"ok": True, "menu": on})
        elif name == "chat":
            user = (q.get("user") or q.get("nickname") or [""])[0]
            text = (q.get("text") or q.get("comment") or q.get("message") or [""])[0]
            if body and not text and (parsed := _parse(body)) is not None:
                text = _first(parsed, ("comment", "message", "text", "content")) or ""
                user = user or b_who or ""
            self._reply(200, {"ok": True, "voted": add_chat(_clean(user), text)})
        elif name == "vote":
            self._reply(200, {"ok": True, "options": start_vote()})
        elif name == "party":  # smart-light party only (e.g. a BetterTok action for a new superfan); ?seconds= sets length
            length = secs if secs and secs > 0 else PARTY_SECONDS
            lights("start", name="party", seconds=round(min(length, 120), 2))
            log(f"{time.strftime('%H:%M:%S')} - light party for {_clean(who) or 'someone'} ({length:g}s)")
            self._reply(200, {"ok": True, "party": length, "lights": bool(LIGHTS_URL)})
        elif name == "command/jumpscare":  # a BetterTok command action: counts like "!jumpscare" in Discord
            names = _viewer_names(body, who) if body else [who]
            ids = [n for n in names if n != who] + [who]  # viewer id / @handle before the display name
            handles = _viewer_handles(body) if body else [(q.get(k) or [""])[0] for k in ("username", "uniqueid")]
            self._reply(200, {"ok": True, "result": tiktok_jumpscare(ids, who, "BetterTok command",
                                                                         _parse(body) if body else dict(q), handles)})
        elif name == "follow":  # BetterTok webhook for follows (fires config.json's "bettertok_follow")
            self._reply(200, {"ok": True, "effect": on_follow(_viewer_names(body, who), _clean(who), "webhook",
                                                              _is_test_viewer(body))})
        elif name == "topsender":
            with lock:
                top_show["until"] = time.time() + TOP_SENDER_SECONDS if senders else 0.0
                any_names = bool(senders)
            self._reply(200, {"ok": True, "names": any_names})
        elif name == "status":
            with lock:  # reply after letting go of the lock, so a slow browser can't hold up the effects
                now = time.time()
                status = {"active": {n: max(0, round(e - now)) for n, e in active.items()},
                          "discord": discord_status["state"], "bettertok": bettertok_status["state"]}
            # keyboard_checked: seconds since the watchdog's last test key got through (it only checks in-game)
            status["hooks"] = {"keyboard_checked": round(now - hook_seen["kb"]) if hook_seen["kb"] else None,
                               "mouse_hook_on": hook_info["mouse_on"], "put_back": hook_info["rehooks"],
                               "game_in_front": focus["game"]}
            status["jumpscares"] = {"people": jumpscare_counts(), "max": DISCORD_MAX_PER_DAY,
                                    "announce": reset_announce_on()}
            self._reply(200, status)
        elif name == "hooks/test":  # drops the keyboard hook the way Windows does, then checks the watchdog fixes it
            if self.command != "POST":
                return self._reply(405, {"error": "use POST"})
            user32.PostThreadMessageW(hook_thread_id["id"], WM_APP_DROPHOOK, 0, 0)
            time.sleep(0.2)
            dropped = check_hooks(strikes=1)
            time.sleep(0.3)
            self._reply(200, {"after_drop": dropped, "after_put_back": check_hooks(strikes=1),
                              "put_back": hook_info["rehooks"]})
        elif name == "jumpscares":
            self._reply(200, {"people": jumpscare_counts(), "max": DISCORD_MAX_PER_DAY, "announce": reset_announce_on()})
        elif name in ("jumpscares/reset", "jumpscares/announce"):
            if self.command != "POST":  # changes things (and can ping @everyone), so a stray link visit can't
                return self._reply(405, {"error": "use POST"})
            if name == "jumpscares/reset":
                self._reply(200, {"ok": True, "announced": reset_jumpscares(_clean(who) or "test panel")})
            else:
                on = (q.get("on") or ["1"])[0] == "1"
                set_reset_announce(on)
                self._reply(200, {"ok": True, "announce": on})
        elif name in ACTIVATE_ROUTES:
            # BetterTok webhooks always send a JSON body, and only gift events name a gift. So a body
            # without a gift is a follow, share or likes goal: it fires the effect but doesn't fill the
            # combo meter or count as a top sender. Plain links with no body (TikFinity, the panel) count as before.
            # An old BetterTok action still sending gifts or follows here would fire them a second time next to
            # the live feed: while the feed is connected, gifts only come from it (config.json "bettertok_gifts"),
            # and a follower only fires once a day.
            is_gift = not body or bool(gift)
            if body and gift and bettertok_status["state"] == "connected":
                log(f"{time.strftime('%H:%M:%S')} - webhook /{name} for {gift} from {who or 'someone'} ignored:"
                    " gifts come from the BetterTok live feed (turn that BetterTok action off)")
                return self._reply(200, {"ok": True, "effect": None, "skipped": "gifts come from the live feed"})
            if body and not gift and _looks_like_follow(body) and follow_is_repeat(_viewer_names(body, who),
                                                                                   _is_test_viewer(body)):
                log(f"{time.strftime('%H:%M:%S')} - follow from {who or 'someone'} (webhook /{name}) already fired today, skipped")
                return self._reply(200, {"ok": True, "effect": None, "skipped": "already fired"})
            self._reply(200, {"ok": True, "effect": activate(name, secs, who, gift, counted=is_gift)})
        else:
            self._reply(404, {"routes": ROUTES})

    def _push_overlay(self):
        """Sends the overlay its state whenever it changes (20 times a second at most), plus a heartbeat every
        second so it knows the connection is alive. Ends when the overlay goes away."""
        if self.command == "HEAD":  # a stream never ends, so a HEAD request would hang
            return self._send(200, b"", "text/event-stream")
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        last, beat = None, 0.0
        try:
            self.wfile.write(b"retry: 1000\n\n")
            while True:
                state = json.dumps(overlay_state(), separators=(",", ":"))
                now = time.time()
                if state != last or now - beat >= 1:
                    self.wfile.write(b"data: " + state.encode() + b"\n\n")
                    self.wfile.flush()
                    last, beat = state, now
                time.sleep(OVERLAY_PUSH_GAP)
        except (OSError, ValueError):
            pass  # the overlay closed or reloaded

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        self.body = self.rfile.read(n) if n else b""
        self.do_GET()

    def do_HEAD(self):
        self.do_GET()

    def do_OPTIONS(self):
        self.send_response(204)
        if urlparse(self.path).path.strip("/").lower() in PRIVATE_ROUTES:  # no go-ahead for other websites
            self.send_header("Content-Length", "0")
            return self.end_headers()
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, HEAD, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.end_headers()


# The BetterTok flashbang.py's own browser source, unchanged, so viewers get flashed + hear the ring
FLASH_PAGE_HTML = """<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;background:transparent;overflow:hidden}
#f{position:fixed;inset:0;background:#fff;opacity:0}</style></head>
<body><div id="f"></div>
<script>
const f=document.getElementById('f');let last=null,token=0;
function flash(){
  const my=++token;
  f.style.transition='none';f.style.opacity=1;
  setTimeout(()=>{ if(my!==token)return;
    f.style.transition='opacity FADEms ease-out';f.style.opacity=0;},HOLD);
}
async function poll(){
  try{
    const r=await fetch('/count',{cache:'no-store'});const j=await r.json();
    if(last===null)last=j.count;
    else if(j.count!==last){last=j.count;flash();}
  }catch(e){}
  setTimeout(poll,120);
}
poll();
</script></body></html>""".replace("FADE", str(round(FLASH_FADE * 1000))).replace("HOLD", str(round(FLASH_HOLD * 1000)))


class FlashbangHandler(Handler):
    """Answers on the BetterTok flashbang.py's port, exactly like it did: /trigger, /count, /ring.wav,
    and its browser source on every other address."""

    def do_GET(self):
        u = urlparse(self.path)
        path = u.path.strip("/").lower()
        if path.startswith("trigger"):
            q = parse_qs(u.query)
            who = (q.get("user") or q.get("nickname") or [""])[0]
            gift = (q.get("gift") or [""])[0]
            activate("flashbang", None, who, gift)
            return self._send(200, b"ok", "text/plain")
        if path.startswith("count"):
            return self._reply(200, {"count": flash["count"]})
        if path.startswith("ring.wav"):
            if not flash["ring"]:
                return self._reply(404, {"error": "no ring sound"})
            with open(flash["ring"], "rb") as f:
                return self._send(200, f.read(), "audio/wav")
        return self._send(200, FLASH_PAGE_HTML.encode(), "text/html")


def hook_thread(ready, result):
    HOOKPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, ctypes.c_int, wt.WPARAM, wt.LPARAM)
    user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wt.HINSTANCE, wt.DWORD]
    user32.SetWindowsHookExW.restype = ctypes.c_void_p
    user32.CallNextHookEx.argtypes = [ctypes.c_void_p, ctypes.c_int, wt.WPARAM, wt.LPARAM]
    user32.CallNextHookEx.restype = ctypes.c_ssize_t
    user32.CreateWindowExW.argtypes = [wt.DWORD, wt.LPCWSTR, wt.LPCWSTR, wt.DWORD, ctypes.c_int, ctypes.c_int,
                                       ctypes.c_int, ctypes.c_int, wt.HWND, wt.HMENU, wt.HINSTANCE, wt.LPVOID]
    user32.CreateWindowExW.restype = wt.HWND
    user32.GetRawInputData.argtypes = [wt.HANDLE, wt.UINT, wt.LPVOID, ctypes.POINTER(wt.UINT), wt.UINT]
    user32.GetRawInputData.restype = wt.UINT
    user32.RegisterRawInputDevices.argtypes = [ctypes.POINTER(RAWINPUTDEVICE), wt.UINT, wt.UINT]
    kernel32 = ctypes.windll.kernel32
    kernel32.GetModuleHandleW.restype = wt.HMODULE

    def proc(nCode, wParam, lParam):
        if nCode == 0:
            try:
                k = KBDLLHOOKSTRUCT.from_address(lParam)
                # Apps that press a key for you (stream tools) sometimes send only the key's name, with no
                # hardware code, so look the code up: otherwise their Ctrl+Alt+F flashbang would never match
                sc = k.scanCode or user32.MapVirtualKeyW(k.vkCode, 0)  # MAPVK_VK_TO_VSC
                if handle_key(sc, wParam in (0x100, 0x104), k.flags, k.dwExtraInfo):
                    return 1
            except Exception:
                traceback.print_exc()
        return user32.CallNextHookEx(None, nCode, wParam, lParam)

    def mproc(nCode, wParam, lParam):
        # mouse moves skip straight through, except the watchdog's test nudge (1px and back, no app sees it)
        if nCode == 0 and wParam == WM_MOUSEMOVE:
            try:
                if MSLLHOOKSTRUCT.from_address(lParam).dwExtraInfo == PROBE:
                    hook_seen["mouse"] = time.time()
                    return 1
            except Exception:
                traceback.print_exc()
        elif nCode == 0 and wParam in (WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONDOWN, WM_RBUTTONUP, WM_MOUSEWHEEL):
            try:
                m = MSLLHOOKSTRUCT.from_address(lParam)
                if handle_mouse(wParam, m.flags, m.dwExtraInfo):
                    return 1
            except Exception:
                traceback.print_exc()
        return user32.CallNextHookEx(None, nCode, wParam, lParam)

    callback = HOOKPROC(proc)  # keep references so they aren't garbage collected
    mcallback = HOOKPROC(mproc)
    module = kernel32.GetModuleHandleW(None)
    result["hook"] = user32.SetWindowsHookExW(13, callback, module, 0)
    msg = wt.MSG()
    user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 0)  # create the message queue
    # hidden window that receives raw mouse movement (only registered while a mouse effect runs)
    raw_hwnd = user32.CreateWindowExW(0x80, "STATIC", "Fortnite Chaos raw input", 0x80000000,
                                      0, 0, 0, 0, None, None, module, None)
    hook_thread_id["id"] = kernel32.GetCurrentThreadId()
    ready.set()
    if not result["hook"]:
        return
    user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
    kb_hook = result["hook"]
    mouse_hook = None
    raw_on = False
    raw_buf = RAWINPUT()
    raw_size = wt.UINT()
    header_size = ctypes.sizeof(RAWINPUTHEADER)

    def put_back(which, old, kind):
        """Hooks only work from the thread that set them, so the watchdog asks this thread to do it."""
        user32.UnhookWindowsHookEx(old)  # fails harmlessly if Windows already removed it
        new = user32.SetWindowsHookExW(kind, callback if kind == 13 else mcallback, module, 0)
        hook_info["rehooks"] += 1
        hook_info["last_rehook"] = time.time()
        log(f"{time.strftime('%H:%M:%S')} - WARNING: Windows removed the {which} hook (it answered too slowly) - "
            + ("put it back" if new else "putting it back failed, trying again in a few seconds"))
        return new

    # hooks need a message loop on their own thread
    while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
        if msg.message == WM_APP_REHOOK:
            if msg.wParam & 1:
                kb_hook = put_back("keyboard", kb_hook, 13) or kb_hook
            if msg.wParam & 2 and mouse_hook:
                mouse_hook = put_back("mouse", mouse_hook, 14) or None
            hook_info["mouse_on"] = bool(mouse_hook)
            continue
        if msg.message == WM_APP_DROPHOOK:  # test only: what Windows does to a slow hook
            user32.UnhookWindowsHookEx(kb_hook)
            continue
        if msg.message == WM_APP_MOUSEHOOK:
            want_hook, want_raw = bool(msg.wParam & 1), bool(msg.wParam & 2)
            if want_hook and not mouse_hook:
                mouse_hook = user32.SetWindowsHookExW(14, mcallback, module, 0)
                if not mouse_hook:
                    log("WARNING: could not install mouse hook, mouse button effects won't work")
            elif not want_hook and mouse_hook:
                user32.UnhookWindowsHookEx(mouse_hook)
                mouse_hook = None
            hook_info["mouse_on"] = bool(mouse_hook)
            if want_raw != raw_on and raw_hwnd:
                dev = RAWINPUTDEVICE(1, 2, 0x100 if want_raw else 0x1, raw_hwnd if want_raw else None)
                if user32.RegisterRawInputDevices(ctypes.byref(dev), 1, ctypes.sizeof(dev)):
                    raw_on = want_raw
                else:
                    log("WARNING: could not read raw mouse, inverted mouse / sensitivity won't work")
            continue
        if msg.message == WM_INPUT and raw_on:
            try:
                raw_size.value = ctypes.sizeof(raw_buf)
                if user32.GetRawInputData(msg.lParam, 0x10000003, ctypes.byref(raw_buf), ctypes.byref(raw_size),
                                          header_size) != 0xFFFFFFFF:
                    m = raw_buf.mouse
                    # real mice only: skip our own injected moves and absolute devices (tablets)
                    if raw_buf.header.dwType == 0 and raw_buf.header.hDevice and m.ulExtraInformation != MAGIC \
                            and not m.usFlags & 1 and (m.lLastX or m.lLastY):
                        handle_raw_move(m.lLastX, m.lLastY)
            except Exception:
                traceback.print_exc()
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))


def run_popups():
    """Shows the click-through banner and the screen effects. Runs on the main thread."""
    import tkinter as tk

    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

    root = tk.Tk()
    root.withdraw()
    sw, sh = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)

    user32.SetWindowPos.argtypes = [wt.HWND, wt.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                    wt.UINT]

    def click_through(w):
        """So overlays never steal clicks OR keyboard focus from your game. Returns the window handle,
        hidden - show it with show(), never with Tk's deiconify()/lift(), which focus the window and
        alt-tab you out of Fortnite."""
        w.update_idletasks()
        hwnd = user32.GetParent(w.winfo_id()) or w.winfo_id()
        style = user32.GetWindowLongW(hwnd, -20)
        # layered | transparent | toolwindow | noactivate
        user32.SetWindowLongW(hwnd, -20, style | 0x80000 | 0x20 | 0x80 | 0x08000000)
        user32.ShowWindow(hwnd, 0)
        return hwnd

    def show(hwnd):
        user32.ShowWindow(hwnd, 4)  # SW_SHOWNOACTIVATE
        # HWND_TOPMOST, with SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010 | 0x0040)

    def hide(hwnd):
        user32.ShowWindow(hwnd, 0)

    def overlay_window(bg, key=None):
        w = tk.Toplevel(root)
        w.overrideredirect(True)
        w.configure(bg=bg)
        w.geometry(f"{sw}x{sh}+0+0")  # main monitor only
        w.attributes("-topmost", True)
        w.attributes("-alpha", 0.0)  # invisible while it is set up
        if key:
            w.attributes("-transparentcolor", key)
        return w

    win = tk.Toplevel(root)
    win.overrideredirect(True)
    win.configure(bg="#111111")
    win.attributes("-topmost", True)
    win.attributes("-alpha", 0.93)
    head = tk.Label(win, text="", font=("Segoe UI", 26, "bold"), fg="#ffffff", bg="#111111")
    head.pack(padx=40, pady=(16, 0))
    detail = tk.Label(win, text="", font=("Segoe UI", 16), fg="#ffcf40", bg="#111111")
    detail.pack(padx=40, pady=(2, 16))
    banner = click_through(win)

    def load_scare(path):
        try:
            img = tk.PhotoImage(file=path)
            zoom = max(1, min(sw // img.width(), sh // img.height()))
            shrink = max(1, -(-img.width() // sw), -(-img.height() // sh))
            return img.zoom(zoom) if zoom > 1 else img.subsample(shrink)
        except Exception:
            log(f"WARNING: couldn't load {os.path.basename(path)}")
            return None

    # Jumpscare clips: decoded once, in the background, into small compressed frames (see-through parts turned into
    # the window's see-through colour), so starting one never lags the game. clip file -> ([(frame, secs)], sound)
    scare_clips = {}

    def load_clips():
        import zlib
        for f in _jumpscare_images():
            path = os.path.join(JUMPSCARE_DIR, f)
            try:
                frames = [(zlib.compress(ppm, 1), secs) for ppm, secs in _clip_frames(path, int(sw * .9), int(sh * .9))]
                if not frames:
                    raise RuntimeError("no frames")
                scare_clips[f] = (frames, _clip_sound(path))
                if len(frames) > 1:  # a still picture keeps the normal jumpscare length
                    jumpscare_seconds[f] = min(JUMPSCARE_MAX_SECONDS, max(1.0, sum(s for _, s in frames)))
            except Exception as e:
                log(f"WARNING: couldn't load jumpscare {f}: {e}")
        if scare_clips:
            log(f"  jumpscares: {len(scare_clips)} clip(s) ready")

    threading.Thread(target=load_clips, daemon=True).start()
    path = _find_file("jumpscare.png")
    scare_img = load_scare(path) if path else None
    sound = _louder_sound(_find_file("jumpscare.wav"))
    heartbeat = _find_file("heartbeat.mp3")
    creeper_sound = _find_file("creeper.wav") or flash["creeper"]

    # Every screen effect gets its window made once, here, and is only shown/hidden after that.
    # (Making a new Tk window while you play would focus it and alt-tab you out of the game.)
    KEY = "#ff00ff"  # this colour is see-through in the windows that use it
    wins = {n: overlay_window(bg, key) for n, bg, key in (
        ("blind", "#000000", KEY), ("fog", "#ffffff", None),
        ("flashbang", "#ffffff", None), ("jumpscare", "#000000", KEY),
        ("fakeban", "#0b0b12", None), ("bsod", "#0078d7", None), ("blink", KEY, KEY),
        ("lowhp", "#b00000", KEY), ("lowhp2", "#b00000", KEY), ("lowhp3", "#b00000", KEY),
        ("creeper", KEY, KEY), ("creeper_face", KEY, KEY), ("dvd", KEY, KEY))}
    c = tk.Canvas(wins["blind"], width=sw, height=sh, bg="#000000", highlightthickness=0)
    c.pack()
    r = sh * BLIND_HOLE
    c.create_oval(sw / 2 - r, sh / 2 - r, sw / 2 + r, sh / 2 + r, fill="#ff00ff", outline="#ff00ff")
    scare_still = tk.Frame(wins["jumpscare"], bg="#000000", width=sw, height=sh)  # the old full-screen jumpscare
    scare_still.place(x=0, y=0)
    if scare_img:
        tk.Label(scare_still, image=scare_img, bg="#000000").place(relx=0.5, rely=0.5, anchor="center")
    else:
        tk.Label(scare_still, text="BOO!", font=("Segoe UI", 200, "bold"), fg="#ff0000",
                 bg="#000000").place(relx=0.5, rely=0.5, anchor="center")
    scare_pic = tk.Label(wins["jumpscare"], bg=KEY, bd=0)  # a clip plays here, over the game
    scare_anim = {"frames": None, "i": 0, "next": 0.0, "img": None}
    scare_by = tk.Label(wins["jumpscare"], text="", font=("Segoe UI", max(18, int(sh * .045)), "bold"),
                        fg="#ffffff", bg="#000000", padx=int(sh * .02))  # who sent it, along the bottom

    # Fake ban: laid out like Fortnite's error box. Sizes are pixels on a 1080p screen, scaled by u.
    ban = tk.Canvas(wins["fakeban"], width=sw, height=sh, bg="#14507f", highlightthickness=0)
    ban.pack()
    ban_img = None
    path = _find_file("fakeban_bg.png")
    if path:
        try:
            ban_img = tk.PhotoImage(file=path)
            ban_img = ban_img.zoom(max(1, math.ceil(sw / ban_img.width())))
            ban.create_image(sw / 2, sh / 2, image=ban_img)
        except Exception:
            log("WARNING: couldn't load fakeban_bg.png")
    u, mid = sh / 1080, sw / 2
    ban.create_oval(mid - 29 * u, 324 * u, mid + 29 * u, 382 * u, fill="#f03c16", outline="")
    ban.create_text(mid, 353 * u, text="!", font=("Impact", -int(46 * u)), fill="#ffffff")
    ban.create_text(mid, 422 * u, text=FAKE_BAN_TITLE, font=("Impact", -int(62 * u), "italic"), fill="#ffffff")
    for y in (470, 627):
        ban.create_polygon(mid - 536 * u, (y + 2) * u, mid + 537 * u, (y - 2) * u, mid + 530 * u, (y + 11) * u,
                           mid - 528 * u, (y + 13) * u, fill="#1763e6", outline="")
    ban.create_text(mid, 552 * u, text=FAKE_BAN_TEXT, font=("Segoe UI", -int(29 * u), "bold"), fill="#86d4ff",
                    justify="center")
    ban.create_rectangle(mid - 96 * u, 660 * u, mid + 96 * u, 716 * u, fill="#e2d900", outline="")
    ban.create_text(mid, 688 * u, text="CONTINUE", font=("Impact", -int(32 * u)), fill="#14202c")
    ban_by = ban.create_text(mid, 760 * u, text="", font=("Segoe UI", -int(24 * u), "bold"), fill="#86d4ff")

    # Fake blue screen
    bs = tk.Frame(wins["bsod"], bg="#0078d7")
    bs.place(x=int(sw * .14), y=int(sh * .16))
    for text, font in ((":(", ("Segoe UI Light", int(sh * .11))),
                       ("Your PC ran into a problem and needs to restart. We're just\ncollecting some error info, "
                        "and then we'll restart for you.", ("Segoe UI", int(sh * .023))),
                       ("20% complete", ("Segoe UI", int(sh * .023))),
                       ("Stop code: TOO_MANY_GIFTS", ("Segoe UI", int(sh * .013)))):
        bsod_code = tk.Label(bs, text=text, font=font, fg="#ffffff", bg="#0078d7", justify="left")
        bsod_code.pack(anchor="w", pady=int(sh * .018))  # the last one made is the stop code

    # Eyelids: two black shapes, moved only while blinking
    lids = tk.Canvas(wins["blink"], width=sw, height=sh, bg=KEY, highlightthickness=0)
    lids.pack()
    lid_t = lids.create_polygon(0, 0, 0, 0, 0, 0, fill="#000000")
    lid_b = lids.create_polygon(0, 0, 0, 0, 0, 0, fill="#000000")

    def set_lids(a):
        top, bottom = [0, 0, sw, 0], [0, sh, sw, sh]
        for i in range(16, -1, -1):
            x = sw * i / 16
            y = a * sh * .55 * (1 + .45 * (2 * i / 16 - 1) ** 2)
            top += [x, y]
            bottom += [x, sh - y]
        lids.coords(lid_t, *top)
        lids.coords(lid_b, *bottom)

    # Low HP: three red layers, each with a smaller hole, so the edges get redder the further out you look
    for n, size in (("lowhp", 0.62), ("lowhp2", 0.74), ("lowhp3", 0.88)):
        rim = tk.Canvas(wins[n], width=sw, height=sh, bg="#b00000", highlightthickness=0)
        rim.pack()
        rim.create_oval(sw / 2 - sw * size / 2, sh / 2 - sh * size / 2, sw / 2 + sw * size / 2, sh / 2 + sh * size / 2,
                        fill=KEY, outline=KEY)

    # Creeper: face first, then a crater (redrawn each time so no two holes match)
    face = tk.Canvas(wins["creeper_face"], width=sw, height=sh, bg=KEY, highlightthickness=0)
    face.pack()
    px = int(sh * .7 / 8)
    fx0, fy0 = (sw - px * 8) // 2, (sh - px * 8) // 2
    for j, row in enumerate(CREEPER_FACE):
        for i, ch in enumerate(row):
            face.create_rectangle(fx0 + i * px, fy0 + j * px, fx0 + (i + 1) * px, fy0 + (j + 1) * px, outline="",
                                  fill=CREEPER_COLORS[ch])
    fuse_flash = face.create_rectangle(fx0, fy0, fx0 + px * 8, fy0 + px * 8, fill="#ffffff", outline="", state="hidden")
    blast = face.create_rectangle(0, 0, sw, sh, fill="#ffffff", outline="", state="hidden")
    crater = tk.Canvas(wins["creeper"], width=sw, height=sh, bg=KEY, highlightthickness=0)
    crater.pack()

    def draw_crater(who=""):
        crater.delete("all")
        b = sh // 18 + 1
        r = sh * CREEPER_HOLE
        char, dirt = ("#1e1a17", "#2a241f", "#3a332d"), ("#5b3d23", "#6f4c2c", "#7d5a36", "#4a4a4a")
        for j in range(-1, sh // b + 2):
            for i in range(-1, sw // b + 2):
                d = math.hypot(i * b + b / 2 - sw / 2, j * b + b / 2 - sh / 2) + random.uniform(-.8, .8) * b
                colour = None
                if d < r:
                    colour = "#000000"
                elif d < r + b * 1.3:
                    colour = random.choice(char)
                elif d < r + b * 2.8:
                    colour = random.choice(dirt) if random.random() < .72 else None
                elif d < r + b * 5 and random.random() < .14:
                    colour = random.choice(dirt)
                if colour:
                    crater.create_rectangle(i * b, j * b, (i + 1) * b, (j + 1) * b, fill=colour, outline="")
        if who:
            crater.create_text(sw / 2, sh / 2, text=f"{who.upper()} WAS HERE", fill="#ffffff",
                               font=("Impact", -int(sh * .07)))

    # DVD bounce: a logo that bounces round the screen, changing colour off every wall
    dvd_c = tk.Canvas(wins["dvd"], width=sw, height=sh, bg=KEY, highlightthickness=0)
    dvd_c.pack()
    dw = int(sw * DVD_SIZE)
    dh = int(dw / 2.2)
    dvd_shape = dvd_c.create_oval(0, 0, dw, dh, fill=DVD_COLORS[0], outline="")
    dvd_text = dvd_c.create_text(dw / 2, dh * .44, text="DVD", fill="#14092b", font=("Impact", -int(dh * .5)))
    dvd_sub = dvd_c.create_text(dw / 2, dh * .8, text="CHAOS VIDEO", fill="#14092b",
                                font=("Segoe UI", -int(dh * .1), "bold"))

    def update_dvd(elapsed, info):
        fx, fy, hits, corner = dvd_pos(elapsed, info["x0"], info["y0"])
        x, y = fx * (sw - dw), fy * (sh - dh)
        dvd_c.coords(dvd_shape, x, y, x + dw, y + dh)
        dvd_c.coords(dvd_text, x + dw / 2, y + dh * .44)
        dvd_c.coords(dvd_sub, x + dw / 2, y + dh * .8)
        dvd_c.itemconfig(dvd_shape, fill=DVD_COLORS[hits % len(DVD_COLORS)])
        if corner and state["dvd_corner"] != hits:  # everyone waits for this
            state["dvd_corner"] = hits
            announce("IT HIT THE CORNER!", "The DVD logo finally did it")

    hwnds = {n: click_through(w) for n, w in wins.items()}
    for n in ("blind", "jumpscare", "fakeban", "bsod", "blink", "creeper", "creeper_face", "dvd"):
        wins[n].attributes("-alpha", 1.0)
    EXTRA_WINDOWS = {"lowhp": ("lowhp2", "lowhp3"), "creeper": ("creeper_face",)}

    state = {"hide_at": 0.0, "heart_at": 0.0, "creeper_stage": "", "dvd_corner": -1, "dvd_shown": None}
    screens = {}  # effect name -> start data while it is on screen

    mci = ctypes.windll.winmm.mciSendStringW

    def play(path):
        """Plays a sound without waiting for it to finish. Uses Windows' media player engine
        (the same kind the jumpscare bot uses) - the basic winsound player fails on this PC."""
        if not path:
            return
        alias = {sound: "scare", heartbeat: "heart", creeper_sound: "creeper"}.get(path, "ring")
        mci(f"close {alias}", None, 0, None)  # a new one cuts off the last one
        if mci(f'open "{path}" type mpegvideo alias {alias}', None, 0, None) == 0:
            mci(f"play {alias}", None, 0, None)
            return
        try:
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception:
            log(f"WARNING: couldn't play {os.path.basename(path)}")

    def start_screen(name, info=None):
        who = (info or {}).get("who", "")
        if name == "fakeban":
            ban.itemconfig(ban_by, text=f"Banned by: {who}" if who else "")
        elif name == "bsod":
            bsod_code.config(text=f"Stop code: {_stop_code(who)}")
        if name == "jumpscare":
            clip = scare_clips.get((info or {}).get("img"))
            if clip:
                wins["jumpscare"].configure(bg=KEY)
                scare_still.place_forget()
                scare_anim.update(frames=clip[0], i=-1, next=0.0)
                update_scare()
                scare_pic.place(relx=0.5, rely=0.5, anchor="center")
            else:
                scare_anim["frames"] = None
                wins["jumpscare"].configure(bg="#000000")
                scare_pic.place_forget()
                scare_still.place(x=0, y=0)
            if who:
                scare_by.config(text=f"Jumpscare from {who}")
                scare_by.place(relx=0.5, rely=0.93, anchor="center")
            else:
                scare_by.place_forget()
            play(clip[1] if clip and clip[1] else sound)
        elif name == "lowhp":
            play(heartbeat)
            state["heart_at"] = time.time()
        elif name == "creeper":
            play(creeper_sound)
            draw_crater(who)
            face.itemconfig(blast, state="hidden")
            face.itemconfig(fuse_flash, state="hidden")
            state["creeper_stage"] = "fuse"
            show(hwnds["creeper_face"])
            return  # the hole only appears when it blows
        elif name == "dvd":
            state["dvd_shown"] = None  # poll() shows it, unless LIVE Studio or a browser is in front
            return
        show(hwnds[name])
        for extra in EXTRA_WINDOWS.get(name, ()):
            show(hwnds[extra])

    def stop_screen(name):
        hide(hwnds[name])
        for extra in EXTRA_WINDOWS.get(name, ()):
            hide(hwnds[extra])
        if name == "lowhp":
            mci("close heart", None, 0, None)

    def update_scare():
        """Shows the next frame of the playing jumpscare clip when its time is up (the last frame stays)."""
        import zlib
        frames = scare_anim["frames"]
        if not frames or time.time() < scare_anim["next"] or scare_anim["i"] >= len(frames) - 1:
            return
        scare_anim["i"] += 1
        frame, secs = frames[scare_anim["i"]]
        scare_anim["img"] = tk.PhotoImage(data=zlib.decompress(frame), format="ppm")
        scare_pic.config(image=scare_anim["img"])
        scare_anim["next"] = max(scare_anim["next"], time.time() - .1) + secs

    def update_creeper(elapsed):
        if elapsed < CREEPER_FUSE:
            face.itemconfig(fuse_flash, state="normal" if elapsed > CREEPER_FUSE * .45 and int(elapsed * 8) % 2 else "hidden")
        elif elapsed < CREEPER_FUSE + CREEPER_BLAST:
            if state["creeper_stage"] == "fuse":
                state["creeper_stage"] = "blast"
                face.itemconfig(blast, state="normal")
        elif state["creeper_stage"] != "hole":
            state["creeper_stage"] = "hole"
            hide(hwnds["creeper_face"])
            show(hwnds["creeper"])

    def update_lowhp(elapsed):
        pulse = lowhp_pulse(elapsed)
        for n in ("lowhp", "lowhp2", "lowhp3"):
            wins[n].attributes("-alpha", .08 + .2 * pulse)
        if heartbeat and time.time() - state["heart_at"] >= LOWHP_SOUND_LENGTH:
            state["heart_at"] = time.time()
            play(heartbeat)

    def poll():
        try:
            while True:
                h, d = popups.get_nowait()
                head.config(text=h)
                detail.config(text=d)
                win.update_idletasks()
                x = (sw - win.winfo_reqwidth()) // 2
                win.geometry(f"+{x}+40")
                show(banner)
                state["hide_at"] = time.time() + POPUP_SECONDS
        except queue.Empty:
            pass
        if state["hide_at"] and time.time() >= state["hide_at"]:
            hide(banner)
            state["hide_at"] = 0.0
        try:
            with lock:
                now = time.time()
                want = {n: (data.get(n), active[n] - now) for n in SCREEN & set(active)}
                flash_total = totals.get("flashbang", 1)
                spent = {n: totals[n] - (active[n] - now) for n in TIMED_SCREEN & set(active)}
            for n in list(screens):
                if n not in want:
                    stop_screen(n)
                    del screens[n]
            new = False
            for n, (started, left) in want.items():
                if n == "fog":
                    wins[n].attributes("-alpha", min(0.85, max(0.0, left / 2 * 0.85)))
                elif n == "flashbang":
                    wins[n].attributes("-alpha", flash_alpha(left, flash_total))
                elif n == "blink":
                    set_lids(blink_amount(spent[n]))
                elif n == "lowhp":
                    update_lowhp(spent[n])
                if n not in screens or screens[n] is not started:  # new, or restarted
                    start_screen(n, started)
                    screens[n] = started
                    new = True
                if n == "jumpscare":
                    update_scare()
                elif n == "creeper":
                    update_creeper(spent[n])
                elif n == "dvd" and started:
                    update_dvd(spent[n], started)
                    # While LIVE Studio or a browser is in front, the overlay's own logo is the one to watch,
                    # so this one hides instead of bouncing a second logo on top of it
                    want = not focus["viewer"]
                    if state["dvd_shown"] != want:
                        state["dvd_shown"] = want
                        (show if want else hide)(hwnds["dvd"])
                        if want and state["hide_at"]:
                            show(banner)  # keep the banner above it
            if new and state["hide_at"]:
                show(banner)  # keep the banner above the effects
        except Exception:
            traceback.print_exc()
        root.after(16 if screens.keys() & {"dvd", "jumpscare"} else 30 if screens.keys() & {"flashbang", "blink", "creeper"} else 50, poll)

    poll()
    root.mainloop()


def main():
    if os.name != "nt":
        raise SystemExit("This script only works on Windows.")

    threading.Thread(target=_log_writer, daemon=True).start()
    try:  # turn off QuickEdit: clicking inside the console window can otherwise freeze output
        k32 = ctypes.windll.kernel32
        h = k32.GetStdHandle(-10)
        mode = wt.DWORD()
        if k32.GetConsoleMode(h, ctypes.byref(mode)):
            k32.SetConsoleMode(h, (mode.value & ~0x0040) | 0x0080)
    except Exception:
        pass

    # Refuse to start if another copy is already running (two copies cancel each other's
    # key remaps, and the old copy would silently keep receiving the webhooks).
    server = None
    for attempt in range(3):  # after a crash restart the old copy may take a moment to let go of the port
        try:
            server = ChaosServer(("0.0.0.0", PORT), Handler)  # home network too, so the panel opens on a tablet
            break
        except OSError:
            if "--restarted" not in sys.argv or attempt == 2:
                break
            time.sleep(1)
    if server is None:
        print(f"\nERROR: another copy of Fortnite Chaos is already running (port {PORT} is taken).")
        print("Close the other window, or run:  taskkill /f /im python.exe   then start this again.")
        input("\nPress Enter to close...")
        raise SystemExit(ALREADY_RUNNING)

    try:  # asks first, and says nothing if there's no update or no internet
        import updater
        print(f"Fortnite Chaos {updater.local_version()}")
        if updater.check_and_prompt():
            server.server_close()
            if "--child" in sys.argv:
                raise SystemExit(RESTART_CODE)  # the restarter opens the new version in this window
            updater.restart(os.path.abspath(__file__))
            return
    except Exception as e:
        print(f"Update check skipped: {e}")

    try:
        flash["ring"] = make_ring()
    except Exception:
        log("WARNING: couldn't make the flashbang sound")
    try:
        flash["creeper"] = make_creeper_sound()
    except Exception:
        log("WARNING: couldn't make the creeper sound")
    _load_gift_files()

    ready, result = threading.Event(), {}
    threading.Thread(target=hook_thread, args=(ready, result), daemon=True).start()
    ready.wait(5)
    if not result.get("hook"):
        raise SystemExit("Could not install keyboard hook.")

    threading.Thread(target=watcher, daemon=True).start()
    threading.Thread(target=focus_watcher, daemon=True).start()
    threading.Thread(target=hook_watchdog, daemon=True).start()
    threading.Thread(target=memory_watcher, daemon=True).start()
    threading.Thread(target=discord_bot, daemon=True).start()
    threading.Thread(target=bettertok_events, daemon=True).start()
    threading.Thread(target=_lights_worker, daemon=True).start()
    threading.Thread(target=vote_loop, daemon=True).start()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        flash_server = ExclusiveServer(("127.0.0.1", FLASHBANG_PORT), FlashbangHandler)
        threading.Thread(target=flash_server.serve_forever, daemon=True).start()
    except OSError:
        print(f"WARNING: port {FLASHBANG_PORT} is taken - close flashbang.py so its links come here.")
    else:
        print(f"  flashbang browser source (same as flashbang.py): http://localhost:{FLASHBANG_PORT}/")
    print(f"Fortnite Chaos ready on http://127.0.0.1:{PORT}/")
    print("  effects: " + ", ".join(ROUTES))
    print(f"  viewer overlay (LIVE Studio Link source): http://127.0.0.1:{PORT}/overlay.html")
    print(f"  test panel (open in a browser): http://127.0.0.1:{PORT}/panel.html")
    ips = lan_ips()
    if ips:
        print(f"  test panel on a tablet or phone (same Wi-Fi): http://{ips[0]}:{PORT}/panel.html")
        for ip in ips[1:3]:
            print(f"    (or, if that one doesn't open: http://{ip}:{PORT}/panel.html)")
    if not _find_file("jumpscare.png"):
        print("  note: no jumpscare.png found, /jumpscare will show BOO! instead")
    wav = _find_file("jumpscare.wav")
    print(f"  jumpscare sound: {wav}" if wav else "  note: no jumpscare.wav found, /jumpscare will be silent")
    print(f"  heartbeat sound: {_find_file('heartbeat.mp3') or 'not found, /lowhp will be silent'}")
    print(f"  gift pictures found: {len(_gift_files)}")
    print("Panic key: F8 restores your controls (and mouse) instantly.")
    if "--restarted" in sys.argv:
        announce("Fortnite Chaos restarted", "It crashed and came straight back")
        print("NOTE: restarted after a crash - the error is above.")

    try:
        run_popups()
    finally:
        clear("closing")


def supervise():
    """Runs Fortnite Chaos and starts it again if it crashes. Closing the window still closes everything."""
    if os.name != "nt" or "--child" in sys.argv:
        return main()
    crashes, restarted = [], False
    while True:
        try:
            code = subprocess.call([sys.executable, os.path.abspath(__file__), "--child"] +
                                   (["--restarted"] if restarted else []), cwd=HERE)
        except KeyboardInterrupt:
            return
        if code in (0, ALREADY_RUNNING):
            return
        if code == RESTART_CODE:  # updated: open the new version
            restarted = False
            continue
        now = time.time()
        crashes = [t for t in crashes if now - t < 120] + [now]
        if len(crashes) > 5:
            print("\nFortnite Chaos crashed 5 times in 2 minutes, so it won't restart again. The error is above.")
            input("Press Enter to close...")
            return
        print(f"\nFortnite Chaos stopped unexpectedly (code {code}). Restarting in 2 seconds...")
        time.sleep(2)
        restarted = True


if __name__ == "__main__":
    supervise()
