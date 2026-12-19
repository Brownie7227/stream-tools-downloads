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
  Superfans can colour the lights from TikTok chat: !red !orange !yellow !lime !green !cyan !teal !blue !purple
  !violet !pink !magenta !white (or "!colour blue"), and !rainbow (always 30s). !leftred / !rightblue (or "!left red")
  colour one bulb. The Lamp turns off while chat colours show. A colour stays until it's changed (only
  !rainbow is timed, then the colour from before comes back), 5s cooldown per viewer, needs the BetterTok live feed (bettertok_api_key). /off or F8 ends it.
  Test without going live: http://127.0.0.1:8766/colour?c=rainbow (or c=blue, c=red..., add &side=left or right).

CHAT COMMANDS (anyone, BetterTok live feed): !hype: hype_goal viewers (default 10) in 2 min = a free mystery
  effect, then 5 min rest. !vote: vote_ask_needed viewers (default 5) in 1 min start a chat vote now. !clip saves a
  marker in Stream Reports\\clip-markers-<date>.csv. Chat replies come from BetterTok's chatbot, not Chaos.
  Test: http://127.0.0.1:8766/chat?user=Test&text=!hype

DISCORD JUMPSCARE (replaces the old Node.js bot.js - no Node needed any more):
  "!jumpscare" in your Discord channel fires /jumpscare, max 3 per person per day.
  The bot token and channel are read from config.json (or "Tiktok Jumpscare\\discord_token.txt", or the old bot.js).
  Uses (and keeps) the same jumpscare-state.json, so reset-jumpscare.bat still resets everyone's limit.

Run:  py -3 fortnite_chaos.py     (leave the window open while streaming)
"""
import base64
import colorsys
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
MAX_LINK_SECONDS = 600  # a link's ?seconds= is capped here
PANIC_SCAN = 0x42  # F8
# (The F5-F11 effect hotkeys were removed on 1 Dec 2026: effects come from links, BetterTok and the panel.)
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
LIGHTS_MENU_SECONDS = 12  # same for the superfan lights menu, every lights_menu_every_minutes (default 7)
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
RAW_MOUSE_EFFECTS = {"invertmouse", "sensitivity",          # need to read raw mouse movement
                     "lookdown", "lookup"}                  # (look down/up cancel moves that look away)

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
                log_stamped((f"back in {focus['name']}, effects on" if is_game
                                                         else f"tabbed out to {focus['front']}, keys and mouse back to normal"))
        except Exception:
            log_error()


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


def log_live(kind, d):
    """Every BetterTok live event (chat, gift, follow, like...), one JSON line in Stream Reports\\live-<date>.jsonl.
    Stream Companion reads it for the regulars book and the dead-chat coach. Never gets in the way of the event."""
    try:
        rec = {"t": round(time.time(), 2), "type": kind, "d": {k: v for k, v in d.items() if k != "emotes"}}
        with _event_lock:
            os.makedirs(APP_LOG_DIR, exist_ok=True)
            with open(os.path.join(APP_LOG_DIR, time.strftime("live-%Y-%m-%d.jsonl")), "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
    except Exception:
        pass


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
hotkeys_down = set()  # Ctrl+Alt+F while held (so key-repeat doesn't re-trigger the flashbang)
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
# No proxy lookup: plain urlopen checks the Windows proxy settings on every call (up to ~30ms spikes).
_direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))


_lights_latest = {}  # screen sync: only the newest colour is worth sending, so updates replace each other
_lights_latest_lock = threading.Lock()  # without it, a send racing the worker could leave an update never queued
_lights_ticket = [0]  # each queued "latest" marker gets a number, so a marker queued before a stop can't send a newer start


def lights(action, **params):
    """Tell the lights plugin about an effect (never blocks: a worker thread sends it)."""
    if not LIGHTS_URL:
        return
    if action == "start" and params.get("name") in ("screen", "music", "battle"):
        name = params["name"]
        with _lights_latest_lock:
            waiting = name in _lights_latest
            if waiting:
                ticket = _lights_latest[name][0]
            else:
                _lights_ticket[0] += 1
                ticket = _lights_ticket[0]
                _lights_q.put(("latest", (name, ticket)))
            _lights_latest[name] = (ticket, params)
        return
    if action == "stop" and params.get("name") in ("screen", "music", "battle"):
        with _lights_latest_lock:  # a start still waiting to go out is older than this stop: drop it
            _lights_latest.pop(params["name"], None)
    _lights_q.put((action, params))


def _lights_extra(name):
    """Extra details some light effects need to stay in step with the screen. Call with the lock held."""
    d = data.get(name) or {}
    if name == "dvd":
        return {"x0": round(d.get("x0", 0), 4), "y0": round(d.get("y0", 0), 4)}
    if name == "spin":
        return {"dir": d.get("dir", 1)}
    return {}


lights_health = {"state": "waiting", "checked": 0.0, "checking": False}  # for the panel: "ok" / "down"


def _lights_worker():
    _high_priority_thread()  # light changes (beats, effects) go out on time even with the CPU maxed
    opener = _direct
    down_until, fails = 0.0, 0
    while True:
        action, params = _lights_q.get()
        if action == "latest":
            name, ticket = params
            with _lights_latest_lock:
                entry = _lights_latest.get(name)
                params = _lights_latest.pop(name)[1] if entry and entry[0] == ticket else None
            action = "start"
            if params is None:
                continue
        if time.time() < down_until and action != "stop":
            continue  # plugin not answering: skip starts. Stops still go out (one try each), so F8 always lands.
        try:
            opener.open(f"{LIGHTS_URL}/fx/{action}?{urlencode(params)}", timeout=0.5).read()
            down_until, fails = 0.0, 0
            lights_health.update(state="ok", checked=time.time())
        except Exception:
            # The first miss is often just a busy plugin: try again in 3s. Missed again = it isn't running: wait
            # LIGHTS_RETRY. (Windows takes ~2s to say "refused", longer than the timeout, so the two look the same.)
            fails += 1
            down_until = time.time() + (3 if fails == 1 else LIGHTS_RETRY)
            lights_health.update(state="down", checked=time.time())


def lights_state():
    """"off" (no lights_url), "ok", "down" or "waiting". Asks the plugin now and then, in the background, so the
    panel's Lights dot stays right even when no effect has run for a while."""
    if not LIGHTS_URL:
        return "off"
    if time.time() - lights_health["checked"] > 15 and not lights_health["checking"]:
        lights_health["checking"] = True

        def ping():
            try:
                _direct.open(
                    f"{LIGHTS_URL}/fx/status", timeout=1).read()
                lights_health["state"] = "ok"
            except Exception:
                lights_health["state"] = "down"
            lights_health.update(checked=time.time(), checking=False)
        threading.Thread(target=ping, daemon=True).start()
    return lights_health["state"]


# ---------------- Bluetooth LED strip (Lotus Lantern / BLEDOM), driven from the tablet ----------------
# The PC's Bluetooth can't reach the strip, so the panel page on the tablet connects to it with Web Bluetooth
# and asks /strip/state a few times a second for the colour to show. The strip copies one of the Tuya bulbs
# (config.json "strip_follows", default "Left Light"), so every effect, chat colour and screen sync shows on it too.
STRIP_FOLLOWS = str(stream_config.get("strip_follows", "Left Light") or "Left Light").lower()
_strip_cache = {"at": 0.0, "state": {"ok": False}}
# The panel can give the strip a colour of its own (Strip picked without the bulb it copies). It keeps that colour
# until the panel colours the strip together with that bulb again, Warm + lamp, or "Turn everything off".
# rainbow_until: a 30s rainbow on the strip alone, then back to its own colour (or to copying the bulb).
_strip_own = {"rgb": None, "rainbow_until": 0.0}


def strip_own(rgb=None, rainbow=False):
    """Give the strip its own colour (0-255 RGB list), a 30s rainbow, or with no arguments: copy the bulb again."""
    if rainbow:
        _strip_own["rainbow_until"] = time.time() + LIGHT_RAINBOW_SECONDS
    else:
        _strip_own.update(rgb=rgb, rainbow_until=0.0)


_strip_lock = threading.Lock()
# The Strip Link app on the tablet (an Android background service) can drive the strip instead of the panel page,
# so the strip keeps going with the screen off or another app in front. It asks /strip/state?link=<what it's doing>
# and Chaos remembers that here for the panel. The panel's Strip button then pauses/resumes it via /strip/pause.
_strip_link = {"at": 0.0, "state": "", "rgb": None}
_strip_paused = {"on": False}
STRIP_LINK_FRESH = 3.0  # seconds: the app counts as running if it asked this recently


def strip_link_status():
    """The tablet app's link for /status, or None when no app has asked lately."""
    if time.time() - _strip_link["at"] > STRIP_LINK_FRESH:
        return {"link": None, "paused": _strip_paused["on"]}
    return {"link": _strip_link["state"], "rgb": _strip_link["rgb"], "paused": _strip_paused["on"]}


def _strip_rgb(dps):
    """A Tuya bulb's data points (20-24) as the strip's on/off + 0-255 RGB, brightness folded in."""
    if dps.get("20") is False:
        return {"on": False, "rgb": [0, 0, 0]}
    hsv = None
    if dps.get("21") == "colour" and isinstance(dps.get("24"), str) and len(dps["24"]) == 12:
        try:
            hsv = [int(dps["24"][i:i + 4], 16) for i in (0, 4, 8)]
        except ValueError:
            pass  # not a colour we can read: show it as white below
    if hsv:
        h, s, v = hsv
        r, g, b = colorsys.hsv_to_rgb((h % 360) / 360, min(s, 1000) / 1000, min(v, 1000) / 1000)
    else:  # white: Tuya temp 0 = warmest, 1000 = coolest; bright 10-1000
        t = min(max(float(dps["23"] if isinstance(dps.get("23"), (int, float)) else 500), 0), 1000) / 1000
        warm, cool = (255, 140, 40), (255, 235, 210)
        k = min(max(float(dps["22"] if isinstance(dps.get("22"), (int, float)) else 1000), 10), 1000) / 1000
        r, g, b = ((warm[i] + (cool[i] - warm[i]) * t) / 255 * k for i in range(3))
    return {"on": True, "rgb": [round(r * 255), round(g * 255), round(b * 255)]}


def strip_state():
    """What the strip should show right now. Cached for 50ms: long enough that two panels open at once share one
    plugin call, short enough to add almost nothing to the strip's lag behind the bulbs (the tablet asks every 200ms)."""
    now = time.time()
    if _strip_own["rainbow_until"] > now:
        r, g, b = colorsys.hsv_to_rgb((now / 6) % 1, 1, 1)
        return {"ok": True, "follows": "rainbow", "on": True, "rgb": [round(r * 255), round(g * 255), round(b * 255)]}
    if _strip_own["rgb"]:
        return {"ok": True, "follows": "own colour", "on": True, "rgb": list(_strip_own["rgb"])}
    if not LIGHTS_URL:
        return {"ok": False, "error": "lights are off (no lights_url)"}
    with _strip_lock:
        if time.time() - _strip_cache["at"] < 0.05:
            return _strip_music(_strip_cache["state"])
        try:
            st = json.loads(_direct.open(
                f"{LIGHTS_URL}/fx/status", timeout=0.5).read())
            bulbs = [b for b in st.get("lights") or [] if "21" in (b.get("dps") or {})]  # bulbs, not the Lamp plug
            # The named bulb while it's connected. If it drops off Wi-Fi its colour freezes, so copy a connected one.
            named = [b for b in bulbs if str(b.get("name", "")).lower() == STRIP_FOLLOWS]
            live = [b for b in named + bulbs if b.get("connected")]
            bulb = (live or named or bulbs or [None])[0]
            state = ({"ok": True, "follows": bulb.get("name"), **_strip_rgb(bulb.get("dps") or {})} if bulb
                     else {"ok": False, "error": "no bulb to copy"})
            running = set(st.get("running") or [])
            music = "music" in running and running <= {"music", "screen"}  # no game effect or chat colour on top
        except Exception:
            state, music = {"ok": False, "error": "lights plugin not answering"}, False
        _strip_cache.update(at=time.time(), state=state, music=music)
        return _strip_music(state)


def _strip_music(state):
    """While music sync drives the lights, the strip gets the beat straight from Chaos: no waiting for the bulbs."""
    if _strip_cache.get("music") and time.time() - _music_now["at"] < 0.5 and _music_now["rgb"]:
        return {"ok": True, "follows": "music", "on": True, "rgb": list(_music_now["rgb"])}
    return state


# ---------------- optional light features: screen sync, sound flashes, power cut ----------------
# Each one is switched on/off by its own Stream Deck key in the lights plugin (saved there, in fx-settings.json).
# Chaos asks the plugin which are on every couple of seconds, and only grabs the screen / listens to the PC's
# sound while that feature is on. Everything here is plain Windows calls, no extra Python packages.
light_features = {"screen": False, "sound": False, "powercut": True, "music": False}
light_bulbs = []  # for the panel's live view: [{name, connected, lamp, on, rgb}], from the plugin every 2s
lights_fx_on = {"on": True}  # the plugin's "Chaos light effects on / off" key
screen_bright = {"pct": 100}  # screen sync brightness % (saved in the plugin, the panel's slider)
SCREEN_SYNC_EVERY = 0.05   # seconds between screen grabs (one takes ~2ms): whenever the bulbs can take their next
                           # change (~1 per 0.35s), the colour sent is at most this old
SCREEN_MIN_WIDTH = 48      # the GPU shrinks the screen to the smallest mip level at least this wide (60x33 on 4K)
SCREEN_SMOOTH = 0.08       # seconds: light smoothing so one odd frame doesn't flash the room...
SCREEN_CUT = 0.35          # ...but a jump this big (0-1, a scene cut) goes straight to the new colour
POWERCUT_SECONDS = 10      # flicker, dark, then the lights snap back (the plugin's powercut effect)
SOUND_FLASH_GAP = 0.9      # at most one sound flash this often
try:
    SOUND_SENSITIVITY = float(stream_config.get("sound_flash_sensitivity", 1) or 1)
except (TypeError, ValueError):
    SOUND_SENSITIVITY = 1.0
SOUND_SENSITIVITY = min(5.0, max(0.2, SOUND_SENSITIVITY))  # higher = more flashes (quieter bangs count)
SOUND_RATIO = 3.2 / SOUND_SENSITIVITY  # a bang = this many times louder than the last couple of seconds...
SOUND_FLOOR = 0.10 / SOUND_SENSITIVITY  # ...and at least this loud (0-1 scale)
# Elgato Wave Link gives every app its own playback device. Sound flashes listen to the Game channel only (no music,
# alerts or voice chat setting them off) and music sync to the Music channel. Matched by the start of the device's
# name; config.json can change them. If the Game channel isn't there (Wave Link closed), flashes use the default device.
SOUND_FLASH_DEVICE = str(stream_config.get("sound_flash_device", "Game (Elgato") or "")
MUSIC_SYNC_DEVICE = str(stream_config.get("music_sync_device", "Music (Elgato") or "Music (Elgato")
MUSIC_SYNC_EVERY = 0.02    # seconds between listens (beats are timed to this; the plugin only gets changes)
MUSIC_BEAT_K = 1.5         # a kick = the bass this many "usual swings" above its ~1s average...
MUSIC_FLOOR = 0.006        # ...and at least this loud (0-1)
MUSIC_KICK_GAP = 0.2       # at most one kick this often
MUSIC_PERIOD = (0.3, 1.0)  # tempos it looks for: 200 down to 60 bpm
MUSIC_MIN_BEAT = 0.36      # the bulbs can't change faster than this (plugin MIN_GAP): faster songs get every other beat
# Seconds early to send each beat once the tempo is known, to make up for the time the bulbs take to change.
# Lights late? raise it in config.json ("music_sync_lead": 0.2). Early? lower it.
try:
    MUSIC_LEAD = min(0.5, max(0.0, float(stream_config.get("music_sync_lead", 0.15) or 0)))
except (TypeError, ValueError):
    MUSIC_LEAD = 0.15


def _light_features_poll():
    """Keeps light_features (and the panel's Lights dot) in step with the plugin."""
    opener = _direct
    while True:
        try:
            st = json.loads(opener.open(f"{LIGHTS_URL}/fx/status", timeout=1).read())
            lights_fx_on["on"] = st.get("enabled") is not False
            if isinstance(st.get("screenBright"), (int, float)):
                screen_bright["pct"] = int(st["screenBright"])
            bulbs = []
            for light in st.get("lights") or []:
                dps = light.get("dps") or {}
                lamp = "21" not in dps  # the Lamp plug only has on/off
                bulbs.append({"name": light.get("name"), "connected": bool(light.get("connected")), "lamp": lamp,
                              **({"on": dps.get("20") is not False, "rgb": None} if lamp else _strip_rgb(dps))})
            light_bulbs[:] = bulbs
            feats = st.get("features") or {}
            for k in light_features:
                if isinstance(feats.get(k), bool):
                    if feats[k] != light_features[k]:
                        log_stamped(f"lights: {k} {'on' if feats[k] else 'off'}")
                    light_features[k] = feats[k]
            lights_health.update(state="ok", checked=time.time())
        except Exception:
            lights_health.update(state="down", checked=time.time())
        time.sleep(2)


def _hdr_to_8bit(v):
    """One HDR (scRGB, linear) channel to an ordinary 0-255 value. Brighter-than-white highlights just max out."""
    v = 0.0 if v != v or v < 0 else min(1.0, v)
    return round(255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))


class _DesktopGrab:
    """Reads the main screen with the Desktop Duplication API (what OBS's display capture uses). The old GDI grab
    read the screen through the desktop's drawing surface, which makes Windows switch a fullscreen game in and out
    of its fast drawing path: that showed up as random flashes on screen. Duplication just copies the finished
    frame, so the game never notices. pixels() -> (r, g, b) tuples, row by row, self.grid = (width, height) of
    them; each one is the GPU's average of a block of the screen (64x64 pixels on a 4K screen)."""

    WAIT_TIMEOUT, ACCESS_LOST = 0x887A0027, 0x887A0026

    def __init__(self):
        P = ctypes.c_void_p
        self.dev, self.ctx, self.dup, self.size = P(), P(), None, None
        self.mip = self.srv = self.staging = None
        self.level, self.grid = 0, (1, 1)
        self.cached, self.hdr = None, False
        level = ctypes.c_uint()
        hr = ctypes.WinDLL("d3d11").D3D11CreateDevice(None, 1, None, 0x20, None, 0, 7, ctypes.byref(self.dev),
                                                      ctypes.byref(level), ctypes.byref(self.ctx))
        if hr < 0:
            raise OSError(f"no Direct3D device (0x{hr & 0xFFFFFFFF:08X})")
        self._open()

    def _open(self):
        """Find the output at the desktop's top-left corner (the main screen) and start duplicating it."""
        P = ctypes.c_void_p
        dxgi_dev, adapter = P(), P()
        _com(self.dev, 0, P, ctypes.POINTER(P))(ctypes.byref(_GUID("54EC77FA-1377-44E6-8C32-88FD5F44C84C")),
                                                 ctypes.byref(dxgi_dev))
        try:
            _com(dxgi_dev, 7, ctypes.POINTER(P))(ctypes.byref(adapter))
            for i in range(8):
                out = P()
                try:
                    _com(adapter, 7, ctypes.c_uint, ctypes.POINTER(P))(i, ctypes.byref(out))
                except OSError:
                    break  # no more outputs on this graphics card
                try:
                    desc = (ctypes.c_byte * 96)()  # DXGI_OUTPUT_DESC: name (64 bytes), then the desktop RECT
                    _com(out, 7, P)(desc)
                    left, top = struct.unpack_from("<ii", bytes(desc), 64)
                    if (left, top) != (0, 0):
                        continue
                    out1 = P()
                    _com(out, 0, P, ctypes.POINTER(P))(ctypes.byref(_GUID("00CDDEA8-939B-4B83-A340-A685226666CC")),
                                                        ctypes.byref(out1))
                    try:
                        dup = P()
                        _com(out1, 22, P, ctypes.POINTER(P))(self.dev, ctypes.byref(dup))
                        self.dup = dup
                        return
                    finally:
                        _com(out1, 2)()
                finally:
                    _com(out, 2)()
            raise OSError("main screen not found on the graphics card")
        finally:
            if adapter:
                _com(adapter, 2)()
            _com(dxgi_dev, 2)()

    def _textures_for(self, tex):
        """The GPU shrinks each screen frame for us: the frame is copied into a texture with a full mip chain,
        GenerateMips averages it down level by level (every pixel counts, not a few samples), and only one small
        level (about 60 pixels wide) is copied back to the CPU. Made again if the screen size or format changes."""
        desc = (ctypes.c_uint * 11)()  # D3D11_TEXTURE2D_DESC
        _com(tex, 10, ctypes.c_void_p)(desc)
        w, h, fmt = desc[0], desc[1], desc[4]
        if fmt not in (87, 91, 10):  # BGRA 8-bit (normal, or sRGB), or 16-bit float RGBA (an HDR screen)
            raise OSError(f"unexpected screen format {fmt}")
        if self.size == (w, h, fmt):
            return
        self._free_textures()
        self.hdr = fmt == 10
        P = ctypes.c_void_p
        level = 0
        while (w >> (level + 1)) >= SCREEN_MIN_WIDTH:
            level += 1
        self.level, self.grid = level, (max(1, w >> level), max(1, h >> level))
        md = (ctypes.c_uint * 11)(w, h, 0, 1, fmt, 1, 0, 0, 0x28, 0, 1)  # all mip levels, render target + shader view, GENERATE_MIPS
        mip, srv, staging = P(), P(), P()
        _com(self.dev, 5, P, P, ctypes.POINTER(P))(md, None, ctypes.byref(mip))
        self.mip = mip
        _com(self.dev, 7, P, P, ctypes.POINTER(P))(mip, None, ctypes.byref(srv))
        self.srv = srv
        sd = (ctypes.c_uint * 11)(self.grid[0], self.grid[1], 1, 1, fmt, 1, 0, 3, 0, 0x20000, 0)  # STAGING, CPU read
        _com(self.dev, 5, P, P, ctypes.POINTER(P))(sd, None, ctypes.byref(staging))
        self.staging, self.size = staging, (w, h, fmt)

    def _free_textures(self):
        for name in ("srv", "mip", "staging"):
            obj = getattr(self, name, None)
            if obj:
                try:
                    _com(obj, 2)()
                except Exception:
                    pass
            setattr(self, name, None)
        self.size = None

    def pixels(self):
        for _ in range(5):  # the first frame (and mouse-only updates) carry no picture: try again for one that does
            out = self._frame()
            if out is not None:
                return out
        raise OSError("no picture from the screen yet")

    def _frame(self):
        P = ctypes.c_void_p
        if not self.dup:
            self._open()
        info = (ctypes.c_byte * 64)()  # DXGI_OUTDUPL_FRAME_INFO
        res = P()
        acquire = ctypes.WINFUNCTYPE(ctypes.c_long, P, ctypes.c_uint, P, ctypes.POINTER(P))(
            ctypes.cast(self.dup, ctypes.POINTER(ctypes.POINTER(P))).contents[8])
        hr = acquire(self.dup, 0 if self.cached else 200, info, ctypes.byref(res))
        if hr & 0xFFFFFFFF == self.WAIT_TIMEOUT:
            return self.cached  # nothing changed on screen since last time (None: still waiting for a first picture)
        if hr & 0xFFFFFFFF == self.ACCESS_LOST:  # resolution change, UAC prompt, fullscreen switch: start again
            _com(self.dup, 2)()
            self.dup = None
            raise OSError("screen changed, reopening")
        if hr < 0:
            raise OSError(f"no screen frame (0x{hr & 0xFFFFFFFF:08X})")
        if not struct.unpack_from("<q", bytes(info))[0]:  # LastPresentTime 0: only the mouse moved, no new picture
            _com(res, 2)()
            _com(self.dup, 14)()  # ReleaseFrame
            return self.cached
        try:
            tex = P()
            _com(res, 0, P, ctypes.POINTER(P))(ctypes.byref(_GUID("6F15AAF2-D208-4E89-9AB4-489535D34F9C")),
                                                ctypes.byref(tex))
            try:
                self._textures_for(tex)
                # CopySubresourceRegion(mip level 0 <- the frame), GenerateMips, then the small level -> staging
                _comv(self.ctx, 46, P, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, P, ctypes.c_uint, P)(
                    self.mip, 0, 0, 0, 0, tex, 0, None)
            finally:
                _com(tex, 2)()
        finally:
            _com(res, 2)()
            _com(self.dup, 14)()  # ReleaseFrame
        _comv(self.ctx, 54, P)(self.srv)  # GenerateMips
        _comv(self.ctx, 46, P, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, ctypes.c_uint, P, ctypes.c_uint, P)(
            self.staging, 0, 0, 0, 0, self.mip, self.level, None)
        mapped = (ctypes.c_byte * 16)()  # D3D11_MAPPED_SUBRESOURCE: data pointer, row pitch, depth pitch
        _com(self.ctx, 14, P, ctypes.c_uint, ctypes.c_int, ctypes.c_uint, P)(self.staging, 0, 1, 0, mapped)
        gw, gh = self.grid
        out = []
        try:
            data, pitch = struct.unpack_from("<QI", bytes(mapped))
            for r in range(gh):
                if self.hdr:  # linear light, 1.0 = normal white: back to everyday 0-255 colours
                    line = ctypes.string_at(data + r * pitch, gw * 8)
                    for x in range(0, gw * 8, 8):
                        out.append(tuple(_hdr_to_8bit(v) for v in struct.unpack_from("<eee", line, x)))
                else:
                    line = ctypes.string_at(data + r * pitch, gw * 4)
                    out.extend((line[x + 2], line[x + 1], line[x]) for x in range(0, gw * 4, 4))
        finally:
            _comv(self.ctx, 15, P, ctypes.c_uint)(self.staging, 0)  # Unmap
        self.cached = out
        return out

    def close(self):
        self._free_textures()
        for obj in (self.dup, self.ctx, self.dev):
            if obj:
                try:
                    _com(obj, 2)()
                except Exception:
                    pass
        self.dup = self.ctx = self.dev = None


def screen_light_colour(pixels):
    """(h 0-360, s 0-1000, v 0-1000) for the bulbs: the screen's main colour (bright, colourful pixels count most,
    so grey HUD and dark corners don't wash it out) at the screen's overall brightness. Dark scenes go properly
    dim (it used to stop at 12%), pure black is the bulbs' lowest brightness."""
    tw = tr = tg = tb = 0.0
    bright = 0
    for r, g, b in pixels:
        mx, mn = max(r, g, b), min(r, g, b)
        bright += mx
        sat = (mx - mn) / mx if mx else 0.0
        wgt = 0.03 + sat * sat * mx / 255
        tw += wgt
        tr += r * wgt
        tg += g * wgt
        tb += b * wgt
    if not pixels or not tw:
        return 0, 0, 10
    r, g, b = tr / tw / 255, tg / tw / 255, tb / tw / 255
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    if not d:
        hue = 0.0
    elif mx == r:
        hue = 60 * (((g - b) / d) % 6)
    elif mx == g:
        hue = 60 * ((b - r) / d + 2)
    else:
        hue = 60 * ((r - g) / d + 4)
    sat = min(1.0, (d / mx if mx else 0) * 1.3)  # a bit punchier than the screen: bulbs look washed out otherwise
    level = min(1.0, bright / len(pixels) / 255 * 1.6)
    return round(hue) % 360, round(sat * 1000), round(10 + 990 * level ** 1.2)


def _crop_bars(pixels, gw, gh):
    """Drops black bars (letterbox above/below a film, pillarbox at the sides) so they don't dim the lights or
    split the halves off-centre. Only near-black rows/columns touching an edge, at most 40% from each side; a
    screen that is dark all over is left alone. -> (pixels, width, height)."""
    dark = lambda pxs: max(max(p) for p in pxs) <= 18
    row = lambda y: pixels[y * gw:(y + 1) * gw]
    col = lambda x: pixels[x::gw]
    if dark(pixels):
        return pixels, gw, gh
    top, bottom, left, right = 0, gh, 0, gw
    while top < gh * 0.4 and dark(row(top)):
        top += 1
    while bottom > gh * 0.6 and dark(row(bottom - 1)):
        bottom -= 1
    while left < gw * 0.4 and dark(col(left)[top:bottom]):
        left += 1
    while right > gw * 0.6 and dark(col(right - 1)[top:bottom]):
        right -= 1
    if (top, bottom, left, right) == (0, gh, 0, gw):
        return pixels, gw, gh
    nw = right - left
    return [pixels[y * gw + x] for y in range(top, bottom) for x in range(left, right)], nw, bottom - top


def _screen_halves(pixels, gw):
    """The screen grid split down the middle: (left pixels, right pixels)."""
    left = [px for i, px in enumerate(pixels) if i % gw < gw // 2]
    right = [px for i, px in enumerate(pixels) if i % gw >= gw // 2]
    return left, right


def _hsv_gap(a, b):
    """How different two bulb colours look, 0 (same) to about 1.4 (opposite)."""
    pa = (a[1] / 1000 * math.cos(math.radians(a[0])), a[1] / 1000 * math.sin(math.radians(a[0])), a[2] / 1000)
    pb = (b[1] / 1000 * math.cos(math.radians(b[0])), b[1] / 1000 * math.sin(math.radians(b[0])), b[2] / 1000)
    return math.dist(pa, pb)


def _glide(old, new, k):
    """Part way from one (h, s, v) to another, the shortest way round the colour wheel. A scene cut (a big jump)
    goes straight there."""
    if not old or _hsv_gap(old, new) >= SCREEN_CUT:
        return new
    dh = ((new[0] - old[0] + 540) % 360) - 180
    return (old[0] + dh * k) % 360, old[1] + (new[1] - old[1]) * k, old[2] + (new[2] - old[2]) * k


def _screen_sync_loop():
    """While screen sync is on: grab the screen 20x a second. The Left Light shows the left half of the screen, the
    Right Light the right half (the plugin matches "l"/"r" to the start of each bulb's name). Every real change
    goes to the plugin, which sends it to the bulbs as soon as they can take one."""
    _high_priority_thread()
    left = right = None
    sent, sent_at, failed, grab, last = None, 0.0, 0, None, 0.0
    while True:
        if not light_features["screen"] or not lights_fx_on["on"]:  # its key is off, or all light effects are
            if grab:
                grab.close()
                grab = None
            left = right = sent = None
            time.sleep(1)
            continue
        started = time.time()
        try:
            if not grab:
                grab = _DesktopGrab()
            px = grab.pixels()
            px, gw, _ = _crop_bars(px, *grab.grid)
            halves = _screen_halves(px, gw)
            failed = 0
        except Exception as e:
            failed += 1
            if failed == 3:
                log_stamped(f"screen sync: can't read the screen ({e})")
            if failed % 5 == 0 and grab:  # keeps failing: start over with a fresh grabber
                grab.close()
                grab = None
            time.sleep(0.5 if failed < 3 else 2)
            continue
        k = 1 - math.exp(-min(0.5, started - last) / SCREEN_SMOOTH) if last else 1
        last = started
        left = _glide(left, screen_light_colour(halves[0]), k)
        right = _glide(right, screen_light_colour(halves[1]), k)
        # hue to 1 degree, saturation/brightness to 0.5%: finer than the bulbs show, coarser than video noise
        now_vals = tuple(round(x) if i % 3 == 0 else round(x / 5) * 5 for i, x in enumerate(left + right))
        # only send changes (and a keep-alive each second: the plugin drops screen sync 3s after the last one)
        if now_vals != sent or time.time() - sent_at >= 1:
            lh, ls, lv, rh, rs, rv = now_vals
            lights("start", name="screen", seconds=3, lh=lh % 360, ls=ls, lv=max(10, lv), rh=rh % 360, rs=rs, rv=max(10, rv))
            sent, sent_at = now_vals, time.time()
        time.sleep(max(0.01, SCREEN_SYNC_EVERY - (time.time() - started)))


# WASAPI loopback (what the speakers / headset are playing), through COM by hand
class _WAVEFORMATEX(ctypes.Structure):
    _fields_ = [("wFormatTag", wt.WORD), ("nChannels", wt.WORD), ("nSamplesPerSec", wt.DWORD),
                ("nAvgBytesPerSec", wt.DWORD), ("nBlockAlign", wt.WORD), ("wBitsPerSample", wt.WORD), ("cbSize", wt.WORD)]


class _GUID(ctypes.Structure):
    _fields_ = [("d1", wt.DWORD), ("d2", wt.WORD), ("d3", wt.WORD), ("d4", ctypes.c_ubyte * 8)]

    def __init__(self, text):
        super().__init__()
        h = text.replace("-", "")
        self.d1, self.d2, self.d3 = int(h[0:8], 16), int(h[8:12], 16), int(h[12:16], 16)
        for i in range(8):
            self.d4[i] = int(h[16 + i * 2:18 + i * 2], 16)


def _com(obj, index, *argtypes):
    """Method `index` of a COM object (its vtable slot), callable with the remaining arguments."""
    vtbl = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
    fn = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *argtypes)(vtbl[index])

    def call(*args):
        hr = fn(obj, *args)
        if hr < 0:
            raise OSError(f"COM call {index} failed: 0x{hr & 0xFFFFFFFF:08X}")
        return hr
    return call


def _comv(obj, index, *argtypes):
    """Like _com, for COM methods that return nothing (no HRESULT to check)."""
    vtbl = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
    fn = ctypes.WINFUNCTYPE(None, ctypes.c_void_p, *argtypes)(vtbl[index])
    return lambda *args: fn(obj, *args)


class _PROPERTYKEY(ctypes.Structure):
    _fields_ = [("fmtid", _GUID), ("pid", wt.DWORD)]


def _find_playback_device(ole, enum, name):
    """The active playback device whose name starts with `name` (case ignored), as (device, full name), or
    (None, ""). Uses the names shown in Windows' sound settings, e.g. "Game (Elgato Virtual Audio)"."""
    P = ctypes.c_void_p
    coll = P()
    _com(enum, 3, ctypes.c_int, wt.DWORD, ctypes.POINTER(P))(0, 1, ctypes.byref(coll))  # eRender, ACTIVE
    key = _PROPERTYKEY()
    key.fmtid, key.pid = _GUID("A45C254E-DF1C-4EFD-8020-67D146A850E0"), 14  # PKEY_Device_FriendlyName
    try:
        count = ctypes.c_uint()
        _com(coll, 3, ctypes.POINTER(ctypes.c_uint))(ctypes.byref(count))
        for i in range(count.value):
            dev = P()
            _com(coll, 4, ctypes.c_uint, ctypes.POINTER(P))(i, ctypes.byref(dev))
            full = ""
            store = P()
            try:
                _com(dev, 4, wt.DWORD, ctypes.POINTER(P))(0, ctypes.byref(store))
                try:
                    pv = (ctypes.c_byte * 24)()  # PROPVARIANT
                    _com(store, 5, P, P)(ctypes.byref(key), pv)
                    vt, ptr = struct.unpack_from("<H", bytes(pv))[0], struct.unpack_from("<Q", bytes(pv), 8)[0]
                    full = ctypes.wstring_at(ptr) if vt == 31 and ptr else ""  # VT_LPWSTR
                    ole.PropVariantClear(pv)
                finally:
                    _com(store, 2)()
            except OSError:
                pass
            if full.lower().startswith(name.lower()):
                return dev, full
            _com(dev, 2)()
    finally:
        _com(coll, 2)()
    return None, ""


class _Loopback:
    """Captures a playback device: the one whose name starts with `device`, else the default. read() -> one
    loudness value (RMS 0-1) per packet, or (loudness, bass loudness) pairs when bass=True."""

    def __init__(self, device="", bass=False, fallback=True):
        P = ctypes.c_void_p
        ole = ctypes.WinDLL("ole32")
        ole.CoInitializeEx(None, 0)
        ole.CoTaskMemFree.argtypes = [P]
        ole.PropVariantClear.argtypes = [P]
        self.ole, self.bass, self.lp, self.lp2 = ole, bass, 0.0, 0.0
        enum = P()
        hr = ole.CoCreateInstance(ctypes.byref(_GUID("BCDE0395-E52F-467C-8E3D-C4579291692E")), None, 23,
                                  ctypes.byref(_GUID("A95664D2-9614-4F35-A746-DE8DB63617E6")), ctypes.byref(enum))
        if hr < 0:
            raise OSError(f"no audio device list (0x{hr & 0xFFFFFFFF:08X})")
        held = [enum]  # everything opened so far, released again if setting up fails (it's retried every few seconds)
        try:
            self._open(ole, enum, device, fallback, held)
        except Exception:
            for obj in reversed(held):
                try:
                    _com(obj, 2)()
                except Exception:
                    pass
            raise

    def _open(self, ole, enum, device, fallback, held):
        P = ctypes.c_void_p
        dev, self.name = (None, "")
        if device:
            try:
                dev, self.name = _find_playback_device(ole, enum, device)
            except OSError:
                dev = None
            if not dev and not fallback:
                raise OSError(f"no playback device called {device}... (is Wave Link running?)")
        if not dev:
            dev = P()
            _com(enum, 4, ctypes.c_int, ctypes.c_int, ctypes.POINTER(P))(0, 0, ctypes.byref(dev))  # eRender, eConsole
            self.name = "the default playback device"
        held.append(dev)
        client = P()
        _com(dev, 3, P, wt.DWORD, P, ctypes.POINTER(P))(
            ctypes.byref(_GUID("1CB9AD4C-DBFA-4C32-B178-C2F568A703B2")), 23, None, ctypes.byref(client))
        held.append(client)
        fmt = ctypes.POINTER(_WAVEFORMATEX)()
        _com(client, 8, ctypes.POINTER(ctypes.POINTER(_WAVEFORMATEX)))(ctypes.byref(fmt))
        self.channels, self.bits = fmt.contents.nChannels, fmt.contents.wBitsPerSample
        self.block = fmt.contents.nBlockAlign
        # shared mode, loopback, 1s buffer, using the device's own mix format (normally 32-bit float)
        try:
            _com(client, 3, ctypes.c_int, wt.DWORD, ctypes.c_longlong, ctypes.c_longlong, P, P)(
                0, 0x00020000, 10_000_000, 0, fmt, None)
        finally:
            ole.CoTaskMemFree(fmt)
        cap = P()
        _com(client, 14, P, ctypes.POINTER(P))(ctypes.byref(_GUID("C8ADBD64-E71E-48A0-A4DE-185C395CD317")),
                                                ctypes.byref(cap))
        held.append(cap)
        self.client, self.cap, self.objs = client, cap, (enum, dev)
        self._next = _com(cap, 5, ctypes.POINTER(ctypes.c_uint32))
        self._get = _com(cap, 3, ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(ctypes.c_uint32),
                         ctypes.POINTER(wt.DWORD), ctypes.c_void_p, ctypes.c_void_p)
        self._release = _com(cap, 4, ctypes.c_uint32)
        _com(client, 10)()  # Start

    def read(self):
        out, self.times = [], []  # times: when each packet was really captured (time.time() seconds)
        size = ctypes.c_uint32()
        self._next(ctypes.byref(size))
        while size.value:
            data, frames, flags = ctypes.c_void_p(), ctypes.c_uint32(), wt.DWORD()
            qpc = ctypes.c_uint64()
            self._get(ctypes.byref(data), ctypes.byref(frames), ctypes.byref(flags), None, ctypes.byref(qpc))
            # Windows stamps each packet with the moment it was played (performance counter, 100ns units; Python's
            # perf_counter reads the same counter), so a busy PC (Fortnite, Game Boost's priorities) reading the
            # packets late doesn't shift the beat
            now = time.time()
            at = now - (time.perf_counter() - qpc.value * 1e-7) if qpc.value else now
            self.times.append(at if abs(at - now) < 2 else now)
            n = frames.value
            if n and not flags.value & 2 and data.value:  # 2 = silent packet
                raw = ctypes.string_at(data.value, n * self.block)
                if self.bits == 32:
                    vals = struct.unpack_from(f"<{len(raw) // 4}f", raw)
                elif self.bits == 16:
                    vals = [v / 32768 for v in struct.unpack_from(f"<{len(raw) // 2}h", raw)]
                else:
                    vals = ()
                vals = vals[::4]  # every 4th sample (one channel, every other frame) is plenty, and keeps this cheap
                rms = math.sqrt(sum(v * v for v in vals) / max(1, len(vals)))
                if self.bass:  # two low-passes in a row (~130 Hz): kick drums and bass, not hi-hats, snares or vocals
                    lp, lp2, acc = self.lp, self.lp2, 0.0
                    for v in vals:
                        lp += 0.05 * (v - lp)
                        lp2 += 0.05 * (lp - lp2)
                        acc += lp2 * lp2
                    self.lp, self.lp2 = lp, lp2
                    out.append((rms, math.sqrt(acc / max(1, len(vals)))))
                else:
                    out.append(rms)
            else:
                out.append((0.0, 0.0) if self.bass else 0.0)
            self._release(n)
            self._next(ctypes.byref(size))
        return out

    def close(self):
        for obj in (self.cap, self.client) + self.objs:
            try:
                _com(obj, 2)()  # Release
            except Exception:
                pass


def _high_priority_thread():
    """Run the calling thread ahead of normal ones (Fortnite's, and anything Game Boost lowered), so beats and light
    changes go out on time when the PC is maxed out. These threads sleep most of the time, so it costs nothing."""
    try:
        k = ctypes.WinDLL("kernel32")
        k.GetCurrentThread.restype = ctypes.c_void_p
        k.SetThreadPriority(ctypes.c_void_p(k.GetCurrentThread()), 2)  # THREAD_PRIORITY_HIGHEST
    except Exception:
        pass


def _sound_flash_loop():
    """While sound flashes are on: listen to what the PC plays and flash the bulbs on a loud bang
    (shots, explosions). A bang = much louder than the last couple of seconds, and loud enough on its own."""
    cap, slow, last_flash, failed, retry_at = None, 0.0, 0.0, 0, 0.0
    said = ""
    _high_priority_thread()
    while True:
        if not light_features["sound"] or not lights_fx_on["on"]:  # its key is off, or all light effects are
            if cap:
                cap.close()
                cap = None
            time.sleep(1)
            continue
        try:
            if cap and cap.name == "the default playback device" and SOUND_FLASH_DEVICE and time.time() > retry_at:
                cap.close()  # Wave Link wasn't running when this started: see if the Game channel is there now
                cap = None
            if not cap:
                cap = _Loopback(SOUND_FLASH_DEVICE)
                slow, retry_at = 0.0, time.time() + 30
                if cap.name != said:  # only when it changes, not every 30s while Wave Link is closed
                    said = cap.name
                    log_stamped(f"sound flashes: listening to {cap.name}")
            for level in cap.read():
                now = time.time()
                if level > SOUND_FLOOR and level > slow * SOUND_RATIO and now - last_flash >= SOUND_FLASH_GAP:
                    last_flash = now
                    lights("start", name="hit", seconds=1)
                slow += (level - slow) * 0.02  # ~2s memory at ~100 packets a second
            failed = 0
        except Exception as e:  # headset unplugged, device changed...: start again in a moment
            failed += 1
            if failed == 3:
                log_stamped(f"sound flashes: can't listen to the PC's sound ({e})")
            if cap:
                cap.close()
            cap = None
            time.sleep(2)
            continue
        time.sleep(0.01)


class _BeatTracker:
    """Finds the beat in the music's bass, learns the tempo, and once the tempo is steady sends each beat a little
    early (MUSIC_LEAD), so the bulbs change on the beat instead of just after it. Until it has the tempo (start of a
    song, no steady drum) it reacts to each kick as it hears it.
    feed(t, bass) once per audio packet (~10ms); due(t) -> True when a beat should go to the lights now.
    Tempo: how the bass's jumps over the last 6s line up with themselves shifted by one beat (autocorrelation), which
    copes with off-beat kicks (hip-hop, drum & bass) that fool a simple "time between kicks"."""
    STEP = 0.01   # seconds per bucket of the jump history
    KEEP = 600    # buckets kept (6s)

    def __init__(self):
        self.mean = self.dev = self.prev = self.prev_rms = 0.0
        self.rephase = 0       # learns in a row that found the beat somewhere else than the grid
        self.last_onset = -9.0
        self.flux = []         # per bucket: how much the bass jumped up
        self.bucket_t = None   # start time of the bucket being filled
        self.bucket = 0.0
        self.learn_at = 0.0
        self.period = 0.0      # seconds per beat while locked to the tempo, else 0
        self.grid = 0.0        # time of the latest beat on the tempo grid (heard or predicted)
        self.missed = 0        # predicted beats in a row with no kick heard near them
        self.sent = -9.0       # when the last beat went to the lights
        self.pending = False   # a kick heard while not locked, to send straight away
        self.count = 0         # beats on the grid, for half-time on fast songs

    def feed(self, t, bass, rms=0.0):
        """One packet's bass loudness (and overall loudness, for snares and claps). Returns True if it's a kick."""
        rise = max(0.0, bass - self.prev) + 0.3 * max(0.0, rms - self.prev_rms)
        self.prev_rms = rms
        if self.bucket_t is None:
            self.bucket_t = t
        while t >= self.bucket_t + self.STEP:  # packets are ~10ms, but not exactly: file them into 10ms buckets
            self.flux.append(self.bucket)
            self.bucket, self.bucket_t = 0.0, self.bucket_t + self.STEP
            if t - self.bucket_t > 1:  # a gap in the audio: start the buckets again from now
                self.bucket_t = t
        if len(self.flux) > self.KEEP:
            del self.flux[:len(self.flux) - self.KEEP]
        self.bucket += rise
        thr = self.mean + MUSIC_BEAT_K * self.dev
        kick = (bass > MUSIC_FLOOR and bass > thr and bass > self.prev * 1.05
                and t - self.last_onset >= MUSIC_KICK_GAP)
        self.mean += (bass - self.mean) * 0.012                 # ~1s average...
        self.dev += (abs(bass - self.mean) - self.dev) * 0.012  # ...and how much it usually swings
        self.prev = bass
        if kick:
            self.last_onset = t
            self._kick(t)
        if t >= self.learn_at:
            self.learn_at = t + 0.5
            self._learn(t)
        return kick

    def _kick(self, t):
        if self.period:
            off = (t - self.grid) % self.period  # how far from the grid: near 0 or near period = on the beat
            off = off - self.period if off > self.period / 2 else off
            if abs(off) < self.period * 0.2:
                beat = t - off  # the grid beat this kick belongs to
                if beat > self.grid - self.period / 2:
                    self.grid = max(self.grid, beat) + off * 0.5  # nudge the grid towards what was heard
                self.missed = 0
            return  # off-beat kicks don't move the beat
        self.grid, self.pending = t, True

    def _learn(self, t):
        f = self.flux
        if len(f) < 300:  # 3s of music first
            return
        m = sum(f) / len(f)
        x = [v - m for v in f]
        energy = sum(v * v for v in x)
        if energy <= 0:
            self.period = 0.0
            return
        lo, hi = int(MUSIC_PERIOD[0] / self.STEP), int(MUSIC_PERIOD[1] / self.STEP)
        score = {}
        for lag in range(lo, hi + 2):
            score[lag] = sum(x[i] * x[i + lag] for i in range(len(x) - lag)) / energy
        best, best_s = None, 0.0
        for lag in range(lo + 1, hi + 1):
            s = score[lag]
            if s < score[lag - 1] or s < score[lag + 1]:
                continue  # only peaks
            # a beat also lines up at 2 beats: count that in, and lean towards ~120 bpm when unsure
            s2 = score.get(lag * 2) if lag * 2 <= hi + 1 else None
            w = s + 0.5 * (s2 if s2 is not None else self._at(x, energy, lag * 2))
            w *= math.exp(-0.5 * (math.log2(lag * self.STEP / 0.5) / 1.0) ** 2)
            if w > best_s:
                best, best_s = lag, w
        if best is None or score[best] < 0.12:  # nothing steady (no drums, or a tempo change going on)
            if self.period and self.missed > 4:
                self.period = 0.0
            return
        a, b, c = score[best - 1], score[best], score[best + 1]  # fine-tune between buckets
        shift = 0.5 * (a - c) / (a - 2 * b + c) if a - 2 * b + c else 0.0
        p = (best + max(-0.5, min(0.5, shift))) * self.STEP
        beat = self._phase(p)  # when the strongest beat in the last few seconds was, on this tempo
        if not self.period or abs(p - self.period) > self.period * 0.04:
            self.grid, self.count, self.rephase = beat, 0, 0
            while self.grid + p < t:
                self.grid += p
            self.period = p
            return
        self.period += (p - self.period) * 0.3
        off = (beat - self.grid) % self.period
        off = off - self.period if off > self.period / 2 else off
        if abs(off) > self.period * 0.15:  # the grid is on the off-beat: move it, if the next look agrees
            self.rephase += 1
            if self.rephase >= 2:
                self.grid += off
                self.rephase = 0
        else:
            self.rephase = 0

    def _phase(self, p):
        """The time of a beat on tempo p that lines up best with the bass's jumps (the last 4s count most)."""
        f, n, step = self.flux, len(self.flux), p / self.STEP
        best_i, best_s = n - 1, -1.0
        for start in range(int(step) + 1):
            s, k, w = 0.0, 0, 1.0
            while True:
                i = n - 1 - start - round(k * step)
                if i < 1:
                    break
                s += w * (f[i] + 0.5 * (f[i - 1] + (f[i + 1] if i + 1 < n else 0)))
                k += 1
                w *= 0.93
            if s > best_s:
                best_i, best_s = n - 1 - start, s
        return self.bucket_t - (n - best_i) * self.STEP

    @staticmethod
    def _at(x, energy, lag):
        if lag >= len(x):
            return 0.0
        return sum(x[i] * x[i + lag] for i in range(len(x) - lag)) / energy

    def due(self, t):
        if self.period:
            nxt = self.grid + self.period
            if t >= nxt + self.period * 0.5:  # no kick heard near that beat: keep the beat going on its own
                self.grid = nxt
                self.missed += 1
                if self.missed > 8:  # the drums stopped or the song changed
                    self.period, self.missed = 0.0, 0
                return False
            if t >= nxt - MUSIC_LEAD and self.sent < nxt - self.period * 0.5:
                self.sent = nxt
                self.count += 1
                if self.period < MUSIC_MIN_BEAT and self.count % 2:  # too fast for the bulbs: every other beat
                    return False
                return True
            return False
        if self.pending:
            self.pending = False
            if t - self.sent >= MUSIC_MIN_BEAT:
                self.sent = t
                return True
        return False

    @property
    def bpm(self):
        """Beats a minute for the panel, folded into 70-175 (a fast song locked on half-beats shows its real tempo)."""
        if not self.period:
            return 0
        b = 60 / self.period
        while b > 175:
            b /= 2
        while b < 70:
            b *= 2
        return round(b)


_music_now = {"rgb": None, "at": 0.0, "bpm": 0}  # music sync's colour right now, for the strip and the panel


def _music_sync_loop():
    """While music sync is on: listen to the Elgato Music channel and put the beat on the bulbs. Each beat moves to
    a new colour and the two bulbs swap; the bulbs are bright on the beat and dimmer between beats (on slow songs,
    where the bulbs are quick enough to show both), brightness following how loud the music is compared with the
    last few seconds, so quiet songs still move. Once it has the tempo, beats go out MUSIC_LEAD early, timed to land
    on the beat. The strip gets the colour straight from here, so it pulses on every beat. Silence = dim."""
    cap, failed = None, 0
    bt, env, peak = _BeatTracker(), 0.0, 0.05
    _high_priority_thread()
    hue = random.uniform(0, 360)
    other = (hue + 180) % 360
    beat_at, beats = 0.0, 0
    sent, sent_at = None, 0.0
    env_at = time.time()
    while True:
        if not light_features["music"] or not lights_fx_on["on"]:  # its key is off, or all light effects are
            if cap:
                cap.close()
                cap = None
            _music_now.update(at=0.0, bpm=0)
            time.sleep(0.5)
            continue
        try:
            if not cap:
                cap = _Loopback(MUSIC_SYNC_DEVICE, bass=True, fallback=False)
                bt, env = _BeatTracker(), 0.0
                log_stamped(f"music sync: listening to {cap.name}")
            packets = cap.read()
            now = time.time()
            for (rms, bass), at in zip(packets, cap.times):  # ~10ms each, the newest last, stamped by Windows
                bt.feed(at, bass, rms)
                env = max(rms, env * 0.97)     # loudness, falling off over ~0.3s
                peak = max(env, peak * 0.9995, 0.02)  # loudest lately, forgotten over ~20s
            if not packets:  # Windows sends nothing at all while nothing plays: fade the loudness by time instead
                env *= 0.97 ** min(1000.0, (now - env_at) / 0.01)
            env_at = now
            if bt.due(now) and env >= 0.003:  # (no beats while it's silent, even if the tempo is still remembered)
                beats, beat_at = beats + 1, now
                other, hue = hue, (hue + random.uniform(60, 140)) % 360
            loud = min(1.0, env / peak)
            hit = now - beat_at < (MUSIC_LEAD if bt.period else 0) + 0.2  # around the beat itself
            if env < 0.003:
                v = 120  # nothing playing
            else:
                v = round(600 + 400 * loud) if hit else round(150 + 450 * loud)
            # the bulbs' beat length (every other beat on fast songs), so the plugin knows when a frame can go between
            p = 0 if not bt.period else round(1000 * bt.period * (2 if bt.period < MUSIC_MIN_BEAT else 1))
            key = (beats, v // 50, p // 20)
            if beats != (sent or (None,))[0] or (key != sent and now - sent_at >= 0.1) or now - sent_at > 1:
                lights("start", name="music", seconds=3, lh=round(hue), ls=1000, lv=v, rh=round(other), rs=1000, rv=v,
                       b=beats, p=p)  # b changes on each beat: the plugin changes the bulbs straight away
                sent, sent_at = key, now
            k = 0.12 if env < 0.003 else max(0.25 + 0.4 * loud, math.exp(-(now - beat_at) / 0.25))
            r, g, b = colorsys.hsv_to_rgb(hue / 360, 1, min(1.0, k))
            _music_now.update(rgb=[round(r * 255), round(g * 255), round(b * 255)], at=now, bpm=bt.bpm)
            failed = 0
        except Exception as e:  # Wave Link closed, channel renamed...: try again in a moment
            failed += 1
            if failed == 1 or failed % 60 == 0:
                log_stamped(f"music sync: can't listen to the music ({e})")
            if cap:
                cap.close()
            cap = None
            _music_now.update(at=0.0, bpm=0)
            time.sleep(3)
            continue
        time.sleep(MUSIC_SYNC_EVERY)


def power_cut(who, why="the power cut"):
    """Flicker, then the whole room goes dark (Lamp too) for a few seconds, then everything snaps back.
    Does nothing while its Stream Deck key has it switched off. Returns True if it went off."""
    if (not LIGHTS_URL or not light_features["powercut"] or not lights_fx_on["on"]
            or lights_health["state"] == "down"):
        return False  # its key is off, all light effects are off, or the lights plugin isn't running
    lights("start", name="powercut", seconds=POWERCUT_SECONDS)
    announce("POWER CUT!", f"{who or 'Someone'} cut the power")
    log_stamped(f"power cut from {who or 'someone'} ({why})")
    return True


popups = queue.Queue()  # (headline, detail) messages for the on-screen banner
stream_banner = {"id": 0, "head": "", "detail": "", "icon": None, "until": 0.0}  # same banner, for viewers (overlay.html)
late_credit = {}  # effect -> (headline, detail, icon) to announce when it ends
wheel = {"id": 0, "names": [], "pick": 0, "until": 0.0}  # the mystery wheel on the overlay
combo = {"times": []}  # when the recent gifts came in
senders = {}  # sender name -> effects sent this stream
top_show = {"next": time.time() + random.uniform(*TOP_SENDER_EVERY), "until": 0.0}
menu = {"on": False}  # gift menu on the overlay
menu_show = {"next": 0.0, "until": 0.0}  # when the gift menu next shows itself
lights_menu = {"on": False}  # superfan light commands menu on the overlay (/lightsmenu toggles it)
lights_menu_show = {"next": time.time() + 150, "until": 0.0}  # first look 2.5 min in, between gift menus
chat = {"last": 0.0}  # when the last chat message arrived
vote = {"id": 0, "options": [], "votes": {}, "until": 0.0, "winner": None, "show_until": 0.0, "next": 0.0,
        "first": 1 + VOTE_OPTIONS}  # number of the first option: rounds swap between 1-4 and 5-8
_logq = queue.Queue()


def log(msg):
    """Never blocks or crashes the caller, even if the console window is paused or closed."""
    _logq.put(msg)


def log_stamped(msg):
    """log() with the time in front: "21:04:13 - msg"."""
    log(f"{time.strftime('%H:%M:%S')} - {msg}")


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


def log_error():
    """Call inside an except block: prints the error AND saves it in the log file, so it can be looked at later."""
    log_stamped("ERROR (please report):\n" + traceback.format_exc().rstrip())


def _thread_crashed(args):
    log_stamped(f"ERROR in {getattr(args.thread, 'name', 'a thread')} (please report):\n"
        + "".join(traceback.format_exception(args.exc_type, args.exc_value, args.exc_traceback)).rstrip())


threading.excepthook = _thread_crashed  # a thread that crashes also lands in the log file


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
                    until=now + VOTE_SECONDS, winner=None, show_until=0.0, started=now,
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
            log_error()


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


# Hold viewer effects (the panel's Hold button, 16 Dec 2026): for a ranked match or a clutch moment. While it's on,
# viewers' gifts, follows and chat effects wait in a queue instead of firing; turning it off plays them one by one,
# HOLD_GAP apart, so nobody's gift is lost. The panel's own buttons still fire straight away.
HOLD_MAX = 40       # a queue longer than this drops the oldest
HOLD_GAP = 4.0      # seconds between held effects when they're let go
_hold = {"on": False, "queue": [], "releasing": False}
_hold_lock = threading.Lock()


def hold_state():
    with _hold_lock:
        return {"on": _hold["on"], "queued": len(_hold["queue"])}


def set_hold(on):
    with _hold_lock:
        _hold["on"] = bool(on)
        start = not on and _hold["queue"] and not _hold["releasing"]
        if start:
            _hold["releasing"] = True
    log_stamped(f"viewer effects {'held' if on else 'live again'}" + (f", playing {len(_hold['queue'])} held" if start else ""))
    if start:
        threading.Thread(target=_release_held, daemon=True).start()
    return hold_state()


def _release_held():
    while True:
        with _hold_lock:
            # "releasing" goes off in the same step as the last check, so a Hold switched off right now
            # still starts a new release (it used to be cleared a moment later, leaving the queue stuck)
            if _hold["on"] or not _hold["queue"]:
                _hold["releasing"] = False
                return
            args = _hold["queue"].pop(0)
        try:
            activate(*args[:4], counted=args[4])
        except Exception as e:
            log_stamped(f"held effect failed: {e}")
        time.sleep(HOLD_GAP)


def activate(name, secs=None, who=None, gift=None, mystery=False, counted=True):
    """Fire an effect. mystery: it came from the wheel. counted: False if this isn't a viewer's gift."""
    if _hold["on"] and not mystery and who != "Test panel":
        with _hold_lock:
            _hold["queue"].append((name, secs, who, gift, counted))
            del _hold["queue"][:-HOLD_MAX]
        log_stamped(f"held /{name} from {_clean(who) or 'someone'} ({len(_hold['queue'])} waiting)")
        return "held"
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
    log_stamped(f"{headline}: {detail}{away}")
    log_event(who, gift, logged, EMOTE_LOCK_SECONDS if left is None else left, mystery)
    return name


def clear(why="timer", names=None):
    """Turn off the given effects (default: all of them)."""
    if names is None and why != "timer":
        lights("stop", name="party", why=why)  # panic/off also ends a superfan light party (not in `active`)
        lights("stop", name="colour", why=why)  # ...and a superfan's chat light colour
        strip_own()  # ...and the strip's own colour from the panel
        lights("stop", name="powercut", why=why)  # ...and a power cut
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
        log_stamped(f"{', '.join(shown)} off ({why})")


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
# Look down / look up: the steady push alone can be beaten by a fast flick (or is weaker while aiming down
# sights), so any real movement away from the floor / sky gets cancelled outright (-1x).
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
        pin = 1 if "lookdown" in active else -1 if "lookup" in active else 0  # +1 = aim pushed down
    if pin and dy * fy * pin < 0:
        fy = 0.0  # this movement would look away from the floor / sky: cancel it
    cx = dx * (fx - 1) + _mouse_rest[0]
    cy = dy * (fy - 1) + _mouse_rest[1]
    ix, iy = int(cx), int(cy)
    _mouse_rest[0], _mouse_rest[1] = cx - ix, cy - iy
    if ix or iy:
        send_mouse(MOUSEEVENTF_MOVE, ix, iy)


# ---------------- effect threads ----------------
def force_emote():
    if not focus["game"] or not focus["fortnite"]:
        log_stamped("forced emote skipped, "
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
        with lock:  # ...including the key a swap is sending instead (W held during invert = S held in game)
            for dst in set(held.values()):
                send_key(dst, True)  # a key-repeat after the emote presses it again, so walking carries on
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
        log_error()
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
    # Tabbed out as it ended: close the map once you're back in the game (up to 2 minutes). Close it even if a new
    # map spam has started: that one counts from a closed map, so this tap keeps its open/closed count right.
    give_up = time.time() + 120
    while is_open and not focus["game"] and time.time() < give_up:
        time.sleep(0.2)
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
    if me is None:  # it ended (e.g. F8) before this thread got going
        return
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
            log_error()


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
            log_error()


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
                log_stamped(f"PC memory at {m.dwMemoryLoad}%")
                ram_warned = True
            elif m.dwMemoryLoad < PC_RAM_WARN_PERCENT - 5:
                ram_warned = False  # warn again only after it has dropped back down
        except Exception:
            log_error()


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
        # write a copy, then swap it in: a crash mid-save can't wipe the old file. One copy per thread, so two
        # saves of the same file at once can't write into the same copy.
        tmp = f"{path}.{threading.get_ident()}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        for attempt in range(5):  # antivirus or a backup app can hold the file for a moment: try again shortly
            try:
                os.replace(tmp, path)
                return
            except PermissionError:
                time.sleep(0.05 * (attempt + 1))
        try:
            os.remove(tmp)  # don't leave the copy lying around
        except OSError:
            pass
        log_stamped(f"WARNING: couldn't save {os.path.basename(path)} (the file is locked by another program)")
    except OSError as e:
        log_stamped(f"WARNING: couldn't save {os.path.basename(path)} ({e.strerror or e})")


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
    log_stamped(f"Discord reset message turned {'on' if on else 'off'}")


def reset_jumpscares(source):
    """Gives everyone their jumpscares back for today, and tells the Discord channel if that's switched on.
    Returns True if the Discord message is being sent."""
    with _jumpscare_lock:
        try:
            os.remove(_jumpscare_path())
        except OSError:
            pass
    log_stamped(f"Discord jumpscares reset ({source})")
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
            log_stamped(f"Discord: couldn't send the reset message (error {e.code}){why}")
        except Exception as e:
            log_stamped(f"Discord: couldn't send the reset message: {e}")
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
        self.last_rx = self.last_ping = time.time()  # for keepalive(): when bytes last arrived / a ping went out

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
                self.last_rx = time.time()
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

    def keepalive(self, idle=25, dead=60):
        """Call every loop. A Wi-Fi blip or sleeping router can drop the connection without either end being told,
        and recv() would then wait forever while everything looks connected. So: quiet for `idle` seconds = send a
        ping (the server must answer with a pong); nothing at all for `dead` seconds = raise, so the caller
        reconnects."""
        now = time.time()
        if now - self.last_rx > dead:
            raise ConnectionError(f"no answer for {dead}s, the connection was lost")
        if now - self.last_rx > idle and now - self.last_ping > idle:
            self.send(b"", opcode=9)
            self.last_ping = now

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
        log_stamped(f"Discord: {name} is out of jumpscares for today")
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
    check they're a superfan. A 1v1 winner's free jumpscare works for anyone. Returns "fired", "out" (used all 3
    today), "not superfan", "repeat" (same command seen twice) or "no viewer"."""
    uid = next((str(i).strip().lstrip("@").lower() for i in ids if i and str(i).strip().lstrip("@")), "")
    name = _clean(name) or _clean(uid) or "Someone"
    if not uid:
        log_stamped(f"TikTok !jumpscare ({source}) skipped: no viewer name in it")
        return "no viewer"
    superfan = _is_superfan(data, handles)
    if not superfan and not perk_left(handles, "jumpscare"):
        log_stamped(f"TikTok: {name} isn't a superfan, no jumpscare ({source})")
        return "not superfan"
    now = time.time()
    with _jumpscare_lock:
        if now - _tiktok_recent.get(uid, 0) < TIKTOK_COMMAND_REPEAT_SECONDS:
            return "repeat"
        _tiktok_recent[uid] = now
    # a superfan uses their 3 a day first; the 1v1 winner's free one is for after those (or for non-superfans)
    if superfan and _discord_allowed("tiktok:" + uid, name):
        log_stamped(f"TikTok: {name} used !jumpscare ({source})")
    elif perk_use(handles, "jumpscare") is not None:
        log_stamped(f"TikTok: {name} used their 1v1 winner !jumpscare ({source})")
    else:
        log_stamped(f"TikTok: {name} is out of jumpscares for today ({source})")
        return "out" if superfan else "not superfan"
    threading.Thread(target=activate, args=(DISCORD_EFFECT,),
                     kwargs={"who": name, "gift": "a Discord jumpscare", "counted": False}, daemon=True).start()
    return "fired"


# Superfans can colour the room lights from TikTok chat: "!red", "!blue" and so on (also "!colour red"), or one bulb
# with "!leftred" / "!rightblue" (also "!left red"). The Lamp goes off while chat colours show (the plugin does that).
# A colour has no time limit: it stays until someone picks another one, or F8 / "Turn everything off".
# Only !rainbow is timed (LIGHT_RAINBOW_SECONDS); after it, the colour from before the rainbow comes back.
# Game effects still take over the lights while they run; the colour comes back afterwards.
# name -> (hue 0-360, saturation 0-1000)
LIGHT_COLOURS = {
    "red": (0, 1000), "orange": (25, 1000), "yellow": (50, 1000), "lime": (90, 1000), "green": (120, 1000),
    "cyan": (180, 1000), "teal": (170, 900), "blue": (230, 1000), "purple": (275, 1000), "violet": (275, 1000),
    "pink": (320, 700), "magenta": (300, 1000), "white": (0, 0),
    "rainbow": None,  # goes round every colour, for LIGHT_RAINBOW_SECONDS only
}
LIGHT_COLOUR_SECONDS = 12 * 3600  # "no time limit": longer than any stream, so a colour stays until it's changed
LIGHT_RAINBOW_SECONDS = 30  # !rainbow always lasts this long
LIGHT_COLOUR_COOLDOWN = 5  # seconds before the same viewer can change the colour again
_colour_recent = {}


LIGHT_SIDES = ("left", "right")  # !leftred / !rightblue: the start of the bulb's name in the lights plugin


def _light_colour_word(text):
    """(side, colour) a chat message asks for, or None. side is "" for both bulbs. "!blue", "!colour blue",
    "!leftred", "!left red", "!colour right blue"."""
    m = re.fullmatch(r"\s*!\s*(?:colou?r\s+)?(left|right)?\s*([a-z]+)\s*", (text or "").lower())
    return (m.group(1) or "", m.group(2)) if m and m.group(2) in LIGHT_COLOURS else None


def tiktok_light_colour(choice, ids, name, data=None, handles=()):
    """A TikTok viewer's !<colour>. choice: (side, colour) from _light_colour_word. Same ids/handles/data as
    tiktok_jumpscare. 1v1 winners get a few picks too. Returns "set", "not superfan", "cooldown", "no viewer" or
    "lights off"."""
    side, colour = choice
    uid = next((str(i).strip().lstrip("@").lower() for i in ids if i and str(i).strip().lstrip("@")), "")
    name = _clean(name) or _clean(uid) or "Someone"
    if not uid:
        return "no viewer"
    superfan = _is_superfan(data, handles)
    if not superfan and not perk_left(handles, "colour"):
        log_stamped(f"TikTok: {name} isn't a superfan, no light colour")
        return "not superfan"
    if not LIGHTS_URL:
        return "lights off"
    now = time.time()
    with _jumpscare_lock:
        if now - _colour_recent.get(uid, 0) < LIGHT_COLOUR_COOLDOWN:
            return "cooldown"
        _colour_recent[uid] = now
    if not superfan:  # a 1v1 winner's pick (superfans pick without limit, so theirs are kept)
        left = perk_use(handles, "colour")
        if left is None:
            return "not superfan"
        log_stamped(f"TikTok: {name} used a 1v1 winner colour pick ({left} left)")
    _set_light_colour(colour, f"TikTok: {name}", side)
    return "set"


def _set_light_colour(colour, who, side=""):
    """Put a LIGHT_COLOURS colour on the lights (side "left" / "right": just that bulb). Returns its seconds."""
    where = {"side": side} if side else {}
    if colour == "rainbow":
        seconds = LIGHT_RAINBOW_SECONDS
        lights("start", name="colour", seconds=seconds, rainbow=1, **where)
    else:
        seconds = LIGHT_COLOUR_SECONDS
        h, s = LIGHT_COLOURS[colour]
        lights("start", name="colour", seconds=seconds, h=h, s=s, **where)
    length = f"{seconds:g}s" if colour == "rainbow" else "until changed"
    log_stamped(f"{who} turned {f'the {side} light' if side else 'the lights'} {colour} ({length})")
    return seconds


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
            log_stamped(f"Discord: {e.args[0] if e.args else e} - reconnecting in {wait}s")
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
        log_stamped(f"follow from {who or 'someone'} ({source}) already fired today, skipped")
        return None
    # a follow isn't a gift: no combo meter, no top sender
    threading.Thread(target=activate, args=(name, None, who, "a follow"),
                     kwargs={"counted": False}, daemon=True).start()
    return name


# ---------------- likes ----------------
# TikTok likes from the BetterTok live feed. The running total goes in Stream Reports\likes.json (so a restart
# mid-stream keeps counting) and every like event in likes-<date>.log (to check the count against TikTok's).
# Each time the total passes a multiple of config "like_party_every" (default 10000, 0 = off) the lights party.
LIKE_PARTY_SECONDS = 10      # light party length at each likes milestone
LIKE_SHOW_EVERY = (240, 420)  # the likes card pops up every 4-7 minutes...
LIKE_SHOW_SECONDS = 8         # ...for this long (longer on a milestone)
LIKE_NEW_STREAM_DROP = 1000   # BetterTok's total dropping by more than this = a new stream
LIKE_STALE_HOURS = 6          # a saved total older than this belongs to an old stream
likes = {"total": 0, "parties": 0, "known": False}  # known: the total is this stream's (saved or counted here)
like_show = {"next": time.time() + random.uniform(*LIKE_SHOW_EVERY), "until": 0.0, "party_until": 0.0}
_likes_lock = threading.Lock()


def _like_every():
    try:
        n = int(stream_config.get("like_party_every", 10000))
    except (TypeError, ValueError):
        n = 10000
    return max(0, n)


def _likes_path():
    return os.path.join(APP_LOG_DIR, "likes.json")


def _load_likes():
    """The saved total, if Chaos was restarted mid-stream. An old stream's total starts again from 0."""
    saved = _read_json(_likes_path())
    try:
        if time.time() - float(saved.get("updated", 0)) < LIKE_STALE_HOURS * 3600:
            likes.update(total=max(0, int(saved.get("total", 0))), parties=max(0, int(saved.get("parties", 0))),
                         known=True)
    except (TypeError, ValueError):
        pass


def _save_likes():
    _write_json(_likes_path(), {"total": likes["total"], "parties": likes["parties"], "updated": time.time()})
    _likes_saved["at"] = time.time()


LIKES_SAVE_GAP = 3.0  # seconds: like events come many a second in a tap battle, so likes.json is saved at most this often
_likes_saved = {"at": 0.0, "pending": False}


def _save_likes_soon():
    """Call with _likes_lock held. Saves now, or once LIKES_SAVE_GAP is up (so the last likes are never left unsaved)."""
    if time.time() - _likes_saved["at"] >= LIKES_SAVE_GAP:
        _save_likes()
    elif not _likes_saved["pending"]:
        _likes_saved["pending"] = True

        def later():
            with _likes_lock:
                _likes_saved["pending"] = False
                _save_likes()
        t = threading.Timer(LIKES_SAVE_GAP, later)
        t.daemon = True
        t.start()


def _log_likes(line):
    try:
        os.makedirs(APP_LOG_DIR, exist_ok=True)
        with open(os.path.join(APP_LOG_DIR, time.strftime("likes-%Y-%m-%d.log")), "a", encoding="utf-8") as f:
            f.write(time.strftime("%H:%M:%S ") + line + "\n")
    except OSError:
        pass


def _int(value):
    try:
        n = int(float(value))
    except (TypeError, ValueError, OverflowError):
        return None
    return n if n >= 0 else None


def reset_likes(why):
    with _likes_lock:
        likes.update(total=0, parties=0, known=True)
        _save_likes()
    _log_likes(f"reset ({why})")


def add_likes(count=0, total=None, who="", source="live feed"):
    """Count likes. total: BetterTok's running total for the stream (trusted when sent, only ever goes up);
    otherwise count is added. Passing a multiple of like_party_every starts a light party. Returns the total."""
    every = _like_every()
    count, total = _int(count) or 0, _int(total)
    party = 0
    with _likes_lock:
        old = likes["total"]
        if total is not None:
            # a new stream: the total fell by over 1000, or to under half (a small earlier stream got stuck before)
            new_stream = total < old - 50 and (total < old - LIKE_NEW_STREAM_DROP or total < old // 2)
            if new_stream or not likes["known"]:
                # a new stream, or the first total since Chaos started with nothing saved: take it as it is,
                # without partying for the milestones it already passed
                likes.update(total=total, parties=total // every if every else 0, known=True)
            elif total > old:
                likes["total"] = total
        else:
            likes["total"] = old + min(count, 100000)
            likes["known"] = True
        new = likes["total"]
        if every and new // every > likes["parties"]:
            likes["parties"] = new // every
            party = likes["parties"] * every  # one party, even if one batch passed two milestones
        _save_likes_soon()
    _log_likes(f"{source} {who or '-'}: +{count} total_likes={'-' if total is None else total} -> {new}")
    if party:
        like_party(party)
    return new


def like_party(milestone):
    lights("start", name="party", seconds=LIKE_PARTY_SECONDS)
    announce(f"{milestone:,} LIKES!", "Thank you! Light party!")
    now = time.time()
    like_show.update(until=now + LIKE_SHOW_SECONDS + 4, party_until=now + LIKE_SHOW_SECONDS + 4)
    log_stamped(f"{milestone:,} likes: light party ({LIKE_PARTY_SECONDS}s)")
    _log_likes(f"party at {milestone}")


def likes_card(now):
    """The overlay's likes card, or None. Shows every few minutes (once there are likes) and on a milestone."""
    if now >= like_show["next"]:
        like_show["next"] = now + random.uniform(*LIKE_SHOW_EVERY)
        if likes["total"] > 0:
            like_show["until"] = max(like_show["until"], now + LIKE_SHOW_SECONDS)
    if now >= like_show["until"]:
        return None
    every, total = _like_every(), likes["total"]
    return {"total": total, "every": every, "goal": (total // every + 1) * every if every else 0,
            "party": now < like_show["party_until"]}


_load_likes()


# ---------------- 1v1 like battles ----------------
# A viewer types !1v1 in TikTok chat, and the next viewer to type it within BATTLE_JOIN_SECONDS takes them on (or the
# panel opens one and the first two in fight). Each fighter's own likes count towards the goal: 1,000-5,000 at random,
# or config.json "battle_goal", or ?goal= on /battle. First there wins. Fighter 1 is BLUE on the Left Light, fighter 2
# RED on the Right Light: each bulb starts at about half brightness and gets brighter the closer its fighter is, with
# the Lamp kept on. The winner's bulb flashes rainbow. The overlay shows a card for each fighter on their side.
BATTLE_COMMAND = str(stream_config.get("battle_command", "!1v1") or "!1v1").strip().lower()
BATTLE_JOIN_SECONDS = 60   # an open challenge waits this long for someone to take it
BATTLE_MAX_SECONDS = 600   # a battle still going after this long goes to whoever is ahead
BATTLE_WIN_SECONDS = 10    # the winner's rainbow, and the result on the overlay
BATTLE_COOLDOWN = 30       # after a battle, before chat can start the next one (the panel can any time)
BATTLE_GOALS = (1000, 5000, 500)  # the random goal: lowest, highest, step
BATTLE_SIDES = ({"side": "l", "team": "BLUE", "h": 215}, {"side": "r", "team": "RED", "h": 355})
BATTLE_RESEND = 10         # seconds: the lights get the battle again this often (they let go after 30s without)
BATTLE_COUNTDOWN = 3       # seconds of "get ready" before likes count, so nobody gets a head start
BATTLE_CLOSE = 0.9         # both this close to the goal (or one of them): final stretch, the bulb pulses
BATTLE_LEAD_GAP = 10       # seconds between "takes the lead!" banners
battle = {"state": "idle", "id": 0, "goal": 0, "fighters": [], "at": 0.0, "until": 0.0, "winner": None,
          "cool_until": 0.0, "sent": 0.0, "go_at": 0.0, "went": False, "leader": None, "lead_at": 0.0}
# state: idle / join / on / done. winner: 0, 1, -1 = draw. leader: who's ahead (None = level)
battle_wins = {"day": "", "n": {}}  # 1v1 wins today per viewer (lower-case name), shown on their card
_battle_lock = threading.Lock()

# 1v1 winner perks: whoever wins a 1v1 gets these to use in TikTok chat, until the end of the day (5am, like the
# Companion's stream day). Each win adds another set, up to BATTLE_PERK_MAX. They work for anyone, superfan or not:
#   !jumpscare  one free jumpscare (on top of a superfan's 3 a day, which it doesn't use up)
#   !red etc.   light colour picks (superfans already have these without limit, so theirs aren't used up)
#   !chaos      one mystery effect, same as a "random" gift
# Matched on the viewer's TikTok id / @handle only (never the display name, which anyone can change).
# Saved in battle-perks.json, so a restart of Chaos doesn't lose them.
BATTLE_PERKS = {"jumpscare": 1, "colour": 3, "chaos": 1}
BATTLE_PERK_MAX = {"jumpscare": 3, "colour": 9, "chaos": 3}
CHAOS_COMMAND = "!chaos"
CHAOS_PERK_EFFECT = "random"
_perks = {"day": "", "p": {}, "loaded": False}  # p: perk id -> {"name", "ids": [...], "wins", "jumpscare", ...}
_perk_recent = {}


def _perk_day(t=None):
    return time.strftime("%Y-%m-%d", time.localtime((t or time.time()) - 5 * 3600))


def _perk_path():
    return os.path.join(HERE, "battle-perks.json")


def _perks_now():
    """The perk table for today (call with _battle_lock held). Loads the saved file the first time."""
    if not _perks["loaded"]:
        _perks["loaded"] = True
        saved = _read_json(_perk_path())
        if isinstance(saved.get("p"), dict):
            _perks.update(day=str(saved.get("day") or ""), p=saved["p"])
    if _perks["day"] != _perk_day():
        _perks.update(day=_perk_day(), p={})
    return _perks["p"]


def _perk_save():
    _write_json(_perk_path(), {"day": _perks["day"], "p": _perks["p"]})


def _perk_find(keys):
    """The perk entry of a viewer with any of these ids (call with _battle_lock held), or None."""
    for e in _perks_now().values():
        if keys & set(e.get("ids") or ()):
            return e
    return None


def perk_grant(ids, name):
    """Give a 1v1 winner a set of perks. Returns their entry (a copy)."""
    keys = _battle_ids(ids)
    if not keys:
        return None
    with _battle_lock:
        e = _perk_find(keys)
        if e is None:
            e = _perks_now()[sorted(keys)[0]] = {"name": name, "ids": [], "wins": 0}
        e["ids"] = sorted(set(e["ids"]) | keys)
        e["name"] = name or e["name"]
        e["wins"] = e.get("wins", 0) + 1
        for k, n in BATTLE_PERKS.items():
            e[k] = min(e.get(k, 0) + n, BATTLE_PERK_MAX[k])
        _perk_save()
        return dict(e)


def perk_left(ids, kind):
    keys = _battle_ids(ids)
    with _battle_lock:
        e = _perk_find(keys) if keys else None
        return e.get(kind, 0) if e else 0


def perk_use(ids, kind):
    """Use one of a viewer's perks. Returns how many are left after it, or None if they had none."""
    keys = _battle_ids(ids)
    with _battle_lock:
        e = _perk_find(keys) if keys else None
        if not e or e.get(kind, 0) <= 0:
            return None
        e[kind] -= 1
        _perk_save()
        return e[kind]


def perk_list():
    """Today's winners and what they have left, for the panel: [{"name", "wins", "jumpscare", "colour", "chaos"}]."""
    with _battle_lock:
        out = [{"name": e["name"], "wins": e.get("wins", 0), **{k: e.get(k, 0) for k in BATTLE_PERKS},
                "test": all(i.startswith("test:") for i in e.get("ids") or ["test:"])}
               for e in _perks_now().values()]
    return sorted(out, key=lambda e: (-e["wins"], e["name"].lower()))


def perk_clear():
    with _battle_lock:
        _perks_now().clear()
        _perk_save()


def perk_tags(ids):
    """Companion's tag for a viewer: "1V1 WINNER" (or "1V1 x2"), or nothing."""
    keys = {str(i).strip().lstrip("@").lower() for i in ids if i and str(i).strip()}
    with _battle_lock:
        e = _perk_find(keys) if keys else None
        if not e or not e.get("wins"):
            return []
        return ["1V1 WINNER" if e["wins"] == 1 else f"1V1 x{e['wins']}"]


def _perk_text(e):
    bits = []
    if e.get("jumpscare"):
        bits.append("!jumpscare")
    if e.get("chaos"):
        bits.append(CHAOS_COMMAND)
    if e.get("colour"):
        bits.append(f"{e['colour']} light colour{'s' if e['colour'] != 1 else ''} (!red, !blue...)")
    return ", ".join(bits)


def tiktok_chaos_perk(handles, name):
    """A viewer's !chaos: one mystery effect if they won a 1v1 today. Returns "fired", "no perk", "repeat" or
    "no viewer"."""
    keys = _battle_ids(handles)
    name = _clean(name) or "Someone"
    if not keys:
        return "no viewer"
    if not perk_left(keys, "chaos"):
        return "no perk"
    now = time.time()
    with _jumpscare_lock:
        uid = sorted(keys)[0]
        if now - _perk_recent.get(uid, 0) < TIKTOK_COMMAND_REPEAT_SECONDS:
            return "repeat"
        _perk_recent[uid] = now
    left = perk_use(keys, "chaos")
    if left is None:
        return "no perk"
    log_stamped(f"TikTok: {name} used their 1v1 winner {CHAOS_COMMAND}")
    threading.Thread(target=activate, args=(CHAOS_PERK_EFFECT,),
                     kwargs={"who": name, "gift": "1v1 winner perk", "counted": False}, daemon=True).start()
    return "fired"


# ---------------- chat commands ----------------
# More TikTok chat commands (from the BetterTok live feed), for everyone. Chaos can't post in TikTok chat, so the
# replies come from BetterTok's own chatbot (set up in the BetterTok app, fixed text); Chaos only does the action.
#   !hype    HYPE_GOAL different viewers inside HYPE_WINDOW seconds fire a free mystery effect, then it rests for
#            HYPE_COOLDOWN.
#   !vote    VOTE_ASK_NEEDED different viewers inside VOTE_ASK_WINDOW seconds start the next chat vote now.
#   !clip    saves a marker (time + who) in Stream Reports\clip-markers-<date>.csv, to find the moment in the replay.
# (!points is BetterTok's own chatbot points.)
# config.json: "hype_goal" (default 10), "vote_ask_needed" (default 5).
# Test without going live: /chat?user=Name&text=!hype (add &id=someid to be a different viewer). The reply says what
# happened, for testing only: nothing is shown on stream.
def _cfg_int(key, default, lo, hi):
    try:
        return max(lo, min(int(stream_config.get(key, default)), hi))
    except (TypeError, ValueError):
        return default


HYPE_GOAL = _cfg_int("hype_goal", 10, 2, 500)
HYPE_WINDOW = 120         # a !hype counts towards the goal for this long
HYPE_COOLDOWN = 300       # after the goal is hit, before it can be hit again
VOTE_ASK_NEEDED = _cfg_int("vote_ask_needed", 5, 1, 100)
VOTE_ASK_WINDOW = 60
VOTE_ASK_COOLDOWN = 180   # chat can't start a vote this soon after the last one started
CLIP_MERGE_SECONDS = 20   # !clip from several viewers this close together is one marker
COMMAND_GAP = 15          # the same viewer's same command only counts once in this long
CHAT_COMMANDS = ("!hype", "!vote", "!clip")

_cmd_lock = threading.Lock()
hype = {"times": {}, "cool_until": 0.0}  # times: viewer -> when they typed !hype
vote_ask = {"times": {}}
_cmd_state = {"clip_at": 0.0}
_cmd_recent = {}   # (viewer, command) -> when it last counted


def _recent(times, now, window):
    for k in [k for k, t in times.items() if now - t >= window]:
        del times[k]
    return len(times)


def _cmd_hype(uid, name, now):
    with _cmd_lock:
        if now < hype["cool_until"]:
            return f"recharging, {int(hype['cool_until'] - now)}s left"
        hype["times"][uid] = now
        n = _recent(hype["times"], now, HYPE_WINDOW)
        if n < HYPE_GOAL:
            return f"{n}/{HYPE_GOAL}"
        hype["times"].clear()
        hype["cool_until"] = now + HYPE_COOLDOWN
    log_stamped(f"TikTok: !hype goal hit ({HYPE_GOAL} viewers), last one {name}")
    threading.Thread(target=activate, args=("random",),
                     kwargs={"who": "CHAT HYPE", "gift": "!hype", "counted": False}, daemon=True).start()
    return "fired"


def _cmd_vote(uid, name, now):
    with lock:
        if now < vote["until"]:
            return "vote already on"
        wait = vote.get("started", 0) + VOTE_ASK_COOLDOWN - now
    if wait > 0:
        return f"too soon, {int(wait)}s left"
    with _cmd_lock:
        vote_ask["times"][uid] = now
        n = _recent(vote_ask["times"], now, VOTE_ASK_WINDOW)
        if n < VOTE_ASK_NEEDED:
            return f"{n}/{VOTE_ASK_NEEDED}"
        vote_ask["times"].clear()
    start_vote()
    log_stamped(f"TikTok: chat started a vote (!vote x{VOTE_ASK_NEEDED}), last one {name}")
    return "vote started"


def _cmd_clip(uid, name, now):
    with _cmd_lock:
        if now - _cmd_state["clip_at"] < CLIP_MERGE_SECONDS:  # the same moment: one marker
            return "same moment"
        _cmd_state["clip_at"] = now
    path = os.path.join(APP_LOG_DIR, time.strftime("clip-markers-%Y-%m-%d.csv", time.localtime(now)))
    try:
        with _event_lock:
            os.makedirs(APP_LOG_DIR, exist_ok=True)
            new = not os.path.exists(path)
            with open(path, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["time", "unix", "who"])
                w.writerow([time.strftime("%H:%M:%S", time.localtime(now)), round(now, 1), name])
    except OSError:
        return "couldn't save"  # e.g. open in Excel
    log_stamped(f"TikTok: CLIP marker from {name}")
    return "marked"


def tiktok_command(text, d):
    """A chat command from CHAT_COMMANDS. Returns what happened (for tests), "" if it was a repeat, or None if the
    message isn't one of them."""
    cmd = (text or "").strip().lower()
    if cmd not in CHAT_COMMANDS:
        return None
    ids = _battle_ids([d.get("viewer_id"), d.get("viewer_username")])
    name = _clean(d.get("display_name") or d.get("viewer_username")) or "Someone"
    uid = sorted(ids)[0] if ids else "name:" + name.lower()
    now = time.time()
    with _cmd_lock:  # the same viewer typing it again (or the same message twice): once in COMMAND_GAP
        if now - _cmd_recent.get((uid, cmd), 0) < COMMAND_GAP:
            return ""
        _cmd_recent[(uid, cmd)] = now
        if len(_cmd_recent) > 2000:
            for k in [k for k, t in _cmd_recent.items() if now - t >= COMMAND_GAP]:
                del _cmd_recent[k]
    try:
        return {"!hype": _cmd_hype, "!vote": _cmd_vote, "!clip": _cmd_clip}[cmd](uid, name, now)
    except Exception:
        log_error()
        return ""


_AVATAR_KEYS = ("avatar", "profile_pic", "profilepic", "picture", "pfp", "profile_image", "profileimage")
_bettertok_fields_logged = set()


def _avatar_url(d, depth=0):
    """A viewer's profile picture from a BetterTok event, wherever it sits (its field name isn't documented):
    the first http(s) link under a key like avatar / profile_picture_url / profilePicture, also inside lists and
    nested objects (TikTok's own shape is {"url_list": [...]}). None if there isn't one."""
    if depth > 4:
        return None
    if isinstance(d, str):
        return d if d.startswith(("https://", "http://")) and len(d) < 2000 else None
    if isinstance(d, list):
        return next((u for u in (_avatar_url(x, depth + 1) for x in d[:5]) if u), None)
    if not isinstance(d, dict):
        return None
    for k, v in d.items():  # keys that name a picture first
        if any(a in str(k).lower().replace("_", "") or a in str(k).lower() for a in _AVATAR_KEYS):
            if u := _avatar_url(v, depth + 1):
                return u
    for k, v in d.items():  # then a viewer/user object that has one inside
        if isinstance(v, dict) and any(w in str(k).lower() for w in ("user", "viewer", "sender", "author")):
            if u := _avatar_url(v, depth + 1):
                return u
    if depth and any(k in d for k in ("url_list", "urls", "url")):  # inside a picture key: {"url_list": [...]}
        return _avatar_url(d.get("url_list") or d.get("urls") or d.get("url"), depth + 1)
    return None


def _log_bettertok_fields(kind, d):
    """Once per run per event type: the field names (no values), to see where the profile picture is."""
    if kind in _bettertok_fields_logged:
        return
    _bettertok_fields_logged.add(kind)
    def names(x, pre=""):
        out = []
        for k, v in x.items():
            out.append(pre + str(k))
            if isinstance(v, dict) and not pre:
                out += names(v, f"{k}.")
        return out
    log(f"BetterTok {kind} fields: {', '.join(names(d))} - profile picture: {'found' if _avatar_url(d) else 'none'}")


def _battle_ids(ids):
    return {str(i).strip().lstrip("@").lower() for i in ids if i and str(i).strip().lstrip("@")}


def _battle_goal(goal=None):
    n = _int(goal) or _int(stream_config.get("battle_goal"))
    if n:
        return max(10, min(n, 1_000_000))
    lo, hi, step = BATTLE_GOALS
    return random.randrange(lo, hi + 1, step)


def battle_open(goal=None, first=None):
    """Open a 1v1 for people to join. first: (ids, name) of the viewer who challenged. Returns False if one is on."""
    now = time.time()
    with _battle_lock:
        if battle["state"] != "idle":
            return False
        fighters = [{"name": first[1], "ids": first[0], "likes": 0, "pic": first[2] if len(first) > 2 else None}] if first else []
        battle.update(state="join", id=battle["id"] + 1, goal=_battle_goal(goal), fighters=fighters, at=now,
                      until=now + BATTLE_JOIN_SECONDS, winner=None)
        g = battle["goal"]
    if first:
        announce("1v1 CHALLENGE!", f"{first[1]} wants a 1v1 to {g:,} likes - type {BATTLE_COMMAND} to fight")
    else:
        announce("1v1 LIKE BATTLE!", f"Type {BATTLE_COMMAND} to join - first two in race to {g:,} likes")
    log_stamped(f"1v1 open ({first[1] if first else 'panel'}), goal {g:,}")
    return True


def battle_join(ids, name, test=False, pic=None):
    """A viewer typed !1v1. Returns "open", "joined", "started", "already in", "busy", "cooldown" or "no viewer"."""
    keys = _battle_ids(ids)
    if not keys:
        return "no viewer"
    name = _clean(name) or _clean(next(iter(keys))) or "Someone"
    with _battle_lock:
        state, cool = battle["state"], battle["cool_until"]
    if state == "idle":
        if time.time() < cool and not test:
            return "cooldown"
        return "open" if battle_open(first=(keys, name, pic)) else "busy"
    now = time.time()
    with _battle_lock:
        if battle["state"] != "join":
            return "busy"
        if any(keys & f["ids"] for f in battle["fighters"]):
            return "already in"
        battle["fighters"].append({"name": name, "ids": keys, "likes": 0, "pic": pic})
        if len(battle["fighters"]) < 2:
            battle["until"] = now + BATTLE_JOIN_SECONDS
            g = battle["goal"]
            started = False
        else:
            go = now + BATTLE_COUNTDOWN
            battle.update(state="on", at=now, go_at=go, went=False, until=go + BATTLE_MAX_SECONDS, leader=None, lead_at=0.0)
            a, b = (f["name"] for f in battle["fighters"])
            g = battle["goal"]
            started = True
    if not started:
        announce("1v1", f"{name} is in - who takes them on? Type {BATTLE_COMMAND}")
        return "joined"
    announce(f"{a} vs {b}!", f"Get ready... first to {g:,} likes wins - {a} BLUE (left light), {b} RED (right light)")
    log_stamped(f"1v1 started: {a} vs {b}, to {g:,} likes")
    _battle_lights()
    return "started"


def battle_like(ids, count, pic=None):
    """Likes from the live feed: a fighter's own likes count for them. pic: their profile picture, if the event
    had one (fills it in when the !1v1 message didn't)."""
    n = _int(count) or 0
    if not n or battle["state"] != "on" or time.time() < battle["go_at"]:
        return  # likes in the countdown don't count
    keys = _battle_ids(ids)
    won = lead = None
    with _battle_lock:
        if battle["state"] != "on":
            return
        f = battle["fighters"]
        for i, x in enumerate(f):
            if keys & x["ids"]:
                if pic and not x.get("pic"):
                    x["pic"] = pic
                x["likes"] = min(x["likes"] + min(n, 10000), battle["goal"])
                if x["likes"] >= battle["goal"]:
                    won = i
                break
        else:
            return
        a, b = f[0]["likes"], f[1]["likes"]
        ahead = 0 if a > b else 1 if b > a else battle["leader"]  # level: the old leader keeps it
        now = time.time()
        if ahead != battle["leader"]:
            # a new leader, once both have got going (5% of the goal), and not more often than every few seconds
            if (battle["leader"] is not None and min(a, b) >= battle["goal"] * 0.05 and won is None
                    and now - battle["lead_at"] >= BATTLE_LEAD_GAP):
                lead = f[ahead]["name"], BATTLE_SIDES[ahead]["team"]
                battle["lead_at"] = now
            battle["leader"] = ahead
    if won is not None:
        battle_end(won, "goal")
        return
    if lead:
        announce(f"{lead[0]} TAKES THE LEAD!", f"{lead[1]} is ahead - keep tapping!")
    _battle_lights()


def battle_end(winner, why):
    """winner: 0 / 1, -1 for a draw, None = whoever is ahead. why: "goal", "time"."""
    with _battle_lock:
        if battle["state"] != "on":
            return
        f = battle["fighters"]
        if winner is None:
            winner = 0 if f[0]["likes"] > f[1]["likes"] else 1 if f[1]["likes"] > f[0]["likes"] else -1
        battle.update(state="done", winner=winner, until=time.time() + BATTLE_WIN_SECONDS)
        scores = [x["likes"] for x in f]
        names = [x["name"] for x in f]
        win_ids = set(f[winner]["ids"]) if winner != -1 else set()
        if winner != -1:
            day = _perk_day()  # the stream day (5am to 5am), same as the winner perks
            if battle_wins["day"] != day:
                battle_wins.update(day=day, n={})
            key = names[winner].lower()
            battle_wins["n"][key] = battle_wins["n"].get(key, 0) + 1
            streak = battle_wins["n"][key]
    if winner == -1:
        announce("IT'S A DRAW!", f"{names[0]} and {names[1]} both got {scores[0]:,} likes")
    else:
        team = BATTLE_SIDES[winner]["team"]
        head = f"{names[winner]} WINS!"
        announce(head, f"{scores[winner]:,} to {scores[1 - winner]:,} likes" + (" - time's up" if why == "time" else "")
                 + (f" - {streak} wins today!" if streak > 1 else f" - rainbow for {team}"))
    log_stamped(f"1v1 over ({why}): {names[0]} {scores[0]:,} - {scores[1]:,} {names[1]}, "
        + ("draw" if winner == -1 else f"{names[winner]} wins"))
    _battle_lights()
    if winner != -1:
        perks = perk_grant(win_ids, names[winner])
        if perks:
            log_stamped(f"1v1 winner perks for {names[winner]}: {_perk_text(perks)}")
            # after the WINS! banner has had its turn on screen
            threading.Timer(POPUP_SECONDS + 0.5, announce, (f"\U0001F3C6 {names[winner]}'s winner perks",
                            f"Type {_perk_text(perks)} - yours until tonight")).start()


def battle_cancel(why):
    with _battle_lock:
        was = battle["state"]
        if was == "idle":
            return False
        battle.update(state="idle", fighters=[], winner=None, cool_until=time.time() + BATTLE_COOLDOWN)
    if was in ("on", "done"):
        lights("stop", name="battle")
    log_stamped(f"1v1 ended ({why})")
    return True


def _battle_lights():
    """Send the battle to the bulbs: colour per side, brighter with progress; the winner's bulb rainbow."""
    with _battle_lock:
        state, f, goal, winner = battle["state"], battle["fighters"], battle["goal"] or 1, battle["winner"]
        if state not in ("on", "done") or len(f) < 2:
            return
        battle["sent"] = time.time()
        p = {}
        for side, x in zip(BATTLE_SIDES, f):
            p[side["side"] + "h"] = side["h"]
            p[side["side"] + "k"] = round(x["likes"] / goal, 3)
            if state == "on" and time.time() < battle["go_at"]:
                p[side["side"] + "k"] = 0  # the countdown: both at half brightness
        if state == "done":
            p["win"] = "draw" if winner == -1 else BATTLE_SIDES[winner]["side"]
            seconds = max(1.0, round(battle["until"] - time.time(), 1))
        else:
            seconds = BATTLE_RESEND * 3
    lights("start", name="battle", seconds=seconds, **p)


def _battle_loop():
    """Times out open challenges, ends battles that drag on, keeps the lights fed, and clears the result."""
    while True:
        time.sleep(1)
        try:
            now = time.time()
            state, until = battle["state"], battle["until"]
            if state == "join" and now >= until:
                names = [f["name"] for f in battle["fighters"]]
                if battle_cancel("nobody joined"):
                    announce("1v1 cancelled", f"Nobody took on {names[0]}" if names else "Not enough people joined")
            elif state == "on" and now >= until:
                battle_end(None, "time")
            elif state == "on" and not battle["went"] and now >= battle["go_at"]:
                battle["went"] = True
                announce("GO! GO! GO!", f"Tap tap tap - first to {battle['goal']:,} likes wins")
                _battle_lights()
            elif state == "on" and now - battle["sent"] >= BATTLE_RESEND:
                _battle_lights()
            elif state == "done" and now >= until:
                with _battle_lock:
                    if battle["state"] == "done":
                        battle.update(state="idle", fighters=[], winner=None, cool_until=now + BATTLE_COOLDOWN)
        except Exception:
            log_error()


def _battle_test(goal):
    """The panel's Test 1v1: two pretend viewers tap likes until one wins."""
    battle_cancel("test")
    battle_open(goal or 1000)
    battle_join(["test:blue"], "Test Blue", test=True)
    battle_join(["test:red"], "Test Red", test=True)
    time.sleep(BATTLE_COUNTDOWN)
    while battle["state"] == "on":
        time.sleep(0.4)
        battle_like(["test:blue"], random.randint(5, 40))
        battle_like(["test:red"], random.randint(5, 40))


def battle_card(now):
    """The overlay's two fighter cards, or None."""
    state, f, goal, winner = battle["state"], list(battle["fighters"]), battle["goal"], battle["winner"]
    if state == "idle":
        return None
    sides = []
    for i, side in enumerate(BATTLE_SIDES):
        x = f[i] if i < len(f) else None
        if not x:
            sides.append({"tag": f"{side['team']} - {max(0, round(battle['until'] - now))}s left",
                          "name": f"Type {BATTLE_COMMAND}", "cnt": "", "k": 0, "cls": "wait", "pic": "", "init": "?"})
            continue
        k = round(x["likes"] / (goal or 1), 3)
        tag, cls = f"{side['team']} TEAM", ""
        if state == "join":
            tag = f"{side['team']} - ready"
        elif state == "done":
            tag, cls = ("DRAW", "") if winner == -1 else ("WINNER!", "win") if winner == i else (tag, "lose")
        elif now < battle["go_at"]:
            tag, cls = f"GET READY... {int(battle['go_at'] - now) + 1}", "ready"
        else:
            if battle["leader"] == i and x["likes"]:
                tag = f"{side['team']} - LEADING"
            if k >= BATTLE_CLOSE:
                cls = "close"
        wins = battle_wins["n"].get(x["name"].lower(), 0) if battle_wins["day"] == _perk_day() else 0
        sides.append({"tag": tag, "name": x["name"], "cnt": f"{x['likes']:,} / {goal:,}", "k": k, "cls": cls,
                      "pic": x.get("pic") or "", "init": (x["name"][:1] or "?").upper(),
                      "sub": f"{wins} win{'s' if wins != 1 else ''} today" if wins else ""})
    return {"state": state, "goal": goal, "sides": sides}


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
    log_live(kind, d)
    if kind == "gift":
        gifts = stream_config.get("bettertok_gifts", {})
        gift = d.get("gift_name") or ""
        route = next((r for g, r in (gifts.items() if isinstance(gifts, dict) else [])
                      if _gift_key(str(g)) == _gift_key(gift)), None)
        if str(route or "").strip().strip("/").lower() == "powercut":  # a light gift, not a game effect
            power_cut(who, gift)
            return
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
    elif kind == "like":
        add_likes(d.get("like_count"), d.get("total_likes"), _clean(who))
        _log_bettertok_fields("like", d)
        if battle["state"] == "on":
            battle_like([d.get("viewer_id"), d.get("viewer_username")], d.get("like_count"), _avatar_url(d))
    elif kind == "stream_start":
        reset_likes("stream started")
    elif kind == "comment":
        text = d.get("comment") or ""
        _log_bettertok_fields("comment", d)
        if text.strip().lower() == BATTLE_COMMAND:  # "!1v1": challenge, or take on, someone in a like battle
            battle_join([d.get("viewer_id"), d.get("viewer_username")], who, pic=_avatar_url(d))
        elif text.strip().lower() == DISCORD_COMMAND:  # "!jumpscare" in TikTok chat works like it does in Discord
            tiktok_jumpscare([d.get("viewer_username"), d.get("viewer_id"), d.get("display_name")], who, "TikTok chat",
                             evt, handles=[d.get("viewer_id"), d.get("viewer_username")])
        elif text.strip().lower() == CHAOS_COMMAND:  # "!chaos": a 1v1 winner's mystery effect
            tiktok_chaos_perk([d.get("viewer_id"), d.get("viewer_username")], who)
        elif tiktok_command(text, d) is not None:  # !hype !vote !clip
            pass
        elif choice := _light_colour_word(text):  # "!blue", "!leftred" etc: superfans colour the room lights
            tiktok_light_colour(choice, [d.get("viewer_username"), d.get("viewer_id"), d.get("display_name")], who,
                                evt, handles=[d.get("viewer_id"), d.get("viewer_username")])
        add_chat(_clean(who), text)  # chat votes


def _bettertok_session(key):
    ws = _Websocket(BETTERTOK_HOST, BETTERTOK_PATH, {"Authorization": f"Bearer {key}"})
    try:
        started = time.time()
        while True:
            ws.keepalive()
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
            log_stamped(f"BetterTok: {text} - reconnecting in {wait}s")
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
                           capture_output=True, text=True, creationflags=0x08000000, timeout=30).stdout.strip().split(",")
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
    try:
        r = subprocess.run([_ffmpeg(), "-v", "error", "-y", "-i", path, "-t", str(JUMPSCARE_MAX_SECONDS), "-vn",
                            *_boost_filter(), out], capture_output=True, creationflags=0x08000000, timeout=60)
    except subprocess.TimeoutExpired:  # a broken file can make ffmpeg hang: play the clip without sound
        return None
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
        try:
            r = subprocess.run([_ffmpeg(), "-v", "error", "-y", "-i", path, *_boost_filter(), out],
                               capture_output=True, creationflags=0x08000000, timeout=60)
        except subprocess.TimeoutExpired:
            r = None
        if r is None or r.returncode != 0 or not os.path.isfile(out):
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


LIGHTS_MENU_COLOURS = ["red", "orange", "yellow", "lime", "green", "cyan", "teal", "blue", "purple", "pink", "magenta",
                       "white"]  # violet is the same as purple, so it's left off the menu
LIGHTS_MENU_HTML = (
    '<div class="mh"><b>SUPERFAN LIGHTS</b><i>Superfans: type a colour in chat</i></div><div class="cs">'
    + "".join('<div class="c" style="--s:hsl(%d,%d%%,%d%%)"><i></i><span>!%s</span></div>' % (
        LIGHT_COLOURS[c][0], LIGHT_COLOURS[c][1] // 10, 95 if not LIGHT_COLOURS[c][1] else 58, c)
        for c in LIGHTS_MENU_COLOURS)
    + '</div><div class="x" style="--c:#ff7ad9"><b>!rainbow</b><span>every colour, %g seconds</span></div>'
      '<div class="x" style="--c:#3fd0ff"><b>!leftred &middot; !rightblue</b><span>just one bulb</span></div>'
      '<div class="mf">Your colour stays <b>TILL SOMEONE CHANGES IT</b></div>' % LIGHT_RAINBOW_SECONDS)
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
/* Side boxes sit in two columns, so they stack instead of landing on each other:
   left  (#lcol, from 22vh down): 1v1 BLUE card, likes card ... top senders, gift combo at the bottom
   right (#rcol, from 5vh down):  gift menu / lights menu, 1v1 RED card (level with BLUE) ... chat vote at the bottom
   Timers stay top centre and the banner bottom centre, clear of both columns. */
#lcol,#rcol{position:fixed;bottom:3vh;display:flex;flex-direction:column;gap:1.2vh;pointer-events:none}
#lcol{left:2vh;top:22vh;width:34vh;align-items:stretch}
#rcol{right:2vh;top:5vh;align-items:flex-end}
.push{margin-top:auto}  /* everything after this sits at the bottom of its column */
#combo{width:100%;box-sizing:border-box;display:none;padding:1.1vh 1.6vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);box-shadow:var(--lift);color:#fff;font:400 2.3vh var(--lucky);letter-spacing:.1vh;text-shadow:0 .25vh 0 rgba(0,0,0,.45)}
#combo .t{display:flex;justify-content:space-between}#combo .s{color:var(--gold)}
#combo .bar{height:1vh;margin-top:.7vh;border-radius:.5vh;background:rgba(255,255,255,.14);overflow:hidden}
#combo .bar i{display:block;height:100%;border-radius:.5vh;background:linear-gradient(90deg,#ffd84d,#ff3b5c);transition:width .2s}
#top{width:100%;box-sizing:border-box;display:none;padding:1.4vh 2vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);border-left:.6vh solid var(--gold);box-shadow:var(--lift);color:#fff;font:700 2.3vh 'Segoe UI',Arial,sans-serif}
#top h3{margin:0 0 .8vh;font:400 2.5vh var(--lucky);letter-spacing:.1vh;color:var(--gold)}#top div{display:flex;justify-content:space-between;gap:1vh;margin-top:.4vh}
#top span:first-child{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#top span:last-child{font-family:var(--lucky);color:var(--gold)}
#likes{width:100%;box-sizing:border-box;display:none;padding:1.1vh 1.6vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);border-left:.6vh solid #ff3b8d;box-shadow:var(--lift);color:#fff;font:400 2.3vh var(--lucky);letter-spacing:.1vh;
  text-shadow:0 .25vh 0 rgba(0,0,0,.45);animation:menuin .4s cubic-bezier(.2,1.3,.4,1)}
#likes .t{display:flex;justify-content:space-between}#likes .n{color:var(--gold)}
#likes .bar{height:1vh;margin-top:.7vh;border-radius:.5vh;background:rgba(255,255,255,.14);overflow:hidden}
#likes .bar i{display:block;height:100%;border-radius:.5vh;background:linear-gradient(90deg,#ff3b8d,#ffd84d);transition:width .4s}
#likes .g{margin-top:.6vh;font:700 1.5vh 'Segoe UI',Arial,sans-serif;letter-spacing:0;color:var(--muted);text-shadow:none}
#likes.party{box-shadow:0 0 3vh #ff3b8d,var(--lift)}#likes.party .g{color:var(--gold)}
.vs{flex:none;width:34vh;box-sizing:border-box;display:none;padding:1.2vh 1.6vh;border-radius:1.6vh;background:var(--glass);
  border:var(--edge);box-shadow:var(--lift);color:#fff;font:400 2.3vh var(--lucky);letter-spacing:.1vh;text-shadow:0 .25vh 0 rgba(0,0,0,.45);
  animation:menuin .4s cubic-bezier(.2,1.3,.4,1)}
#vsl{width:100%;--c:#4d9bff;border-left:.6vh solid var(--c)}#vsr{--c:#ff4058;border-right:.6vh solid var(--c);text-align:right}
#vsr{margin-top:17vh}  /* the menus above it are hidden in a 1v1, so this puts it level with BLUE (22vh) */
.vs .top{display:flex;align-items:center;gap:1.2vh;min-width:0}#vsr .top{flex-direction:row-reverse}.vs .txt{flex:1;min-width:0}
.vs .pf{flex:none;position:relative;width:7.5vh;height:7.5vh;border-radius:50%;overflow:hidden;display:grid;place-items:center;
  background:var(--c);border:.4vh solid var(--c);font:400 3.8vh var(--lucky);color:#fff;box-shadow:0 0 1.6vh var(--c)}
.vs .pf img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vs.wait .pf{background:rgba(255,255,255,.1);border-style:dashed;box-shadow:none}
.vs.win .pf{border-color:var(--gold);box-shadow:0 0 2.4vh var(--gold)}
.vs .team{font-size:2vh;color:var(--c)}
.vs .who{font-size:3.8vh;line-height:1.1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vs .cnt{font-size:2.8vh;color:var(--gold)}
.vs .sub{font:700 1.6vh 'Segoe UI',Arial,sans-serif;letter-spacing:0;color:var(--muted);text-shadow:none}.vs .sub:empty{display:none}
.vs.ready .team{color:var(--gold);font-size:2.6vh}
.vs.close{animation:vsclose .6s ease-in-out infinite alternate}.vs.close .team{color:var(--gold)}
@keyframes vsclose{from{box-shadow:var(--lift)}to{box-shadow:0 0 3.5vh var(--c),var(--lift)}}
.vs .bar{height:2vh;margin-top:.7vh;border-radius:1vh;background:rgba(255,255,255,.14);overflow:hidden}
.vs .bar i{display:block;height:100%;width:0;border-radius:.7vh;background:var(--c);transition:width .3s}
#vsr .bar i{margin-left:auto}
.vs.wait .who{font-size:2.4vh;color:var(--muted)}
.vs.win{animation:vswin .5s steps(1) infinite}.vs.win .team{color:var(--gold)}
.vs.win .bar i{background:linear-gradient(90deg,#ff3b5c,#ffb020,#ffd84d,#3ecf8e,#3fd0ff,#9b6bff,#ff7ad9)}
@keyframes vswin{0%{box-shadow:0 0 3vh #ff3b5c,var(--lift);border-color:#ffd84d}33%{box-shadow:0 0 3vh #3ecf8e,var(--lift);border-color:#3fd0ff}
  66%{box-shadow:0 0 3vh #9b6bff,var(--lift);border-color:#ff7ad9}}
.vs.lose{opacity:.55}
#vote{flex:none;width:34vh;display:none;box-sizing:border-box;padding:1.3vh 1.6vh;
  border-radius:1.6vh;background:var(--glass);border:var(--edge);border-left:.6vh solid #3fd0ff;box-shadow:var(--lift);color:#fff;font:700 2.1vh 'Segoe UI',Arial,sans-serif}
#vote h3{margin:0 0 .8vh;font:400 2.3vh var(--lucky);letter-spacing:.1vh;color:#3fd0ff;display:flex;justify-content:space-between}
#vote .o{display:grid;grid-template-columns:3vh 1fr 3vh;align-items:center;gap:.8vh;margin-top:.5vh;padding:.4vh .7vh;border-radius:.9vh;background:rgba(255,255,255,.06)}
#vote .o b{font:400 2.2vh var(--lucky);color:var(--gold)}#vote .o.win{background:#ff3b5c;box-shadow:0 0 1.6vh rgba(255,59,92,.7)}
#vote .bar{grid-column:2/4;height:.7vh;border-radius:.4vh;background:rgba(255,255,255,.15);overflow:hidden}
#vote .bar i{display:block;height:100%;background:linear-gradient(90deg,#3fd0ff,#ffd84d);transition:width .3s}
#fakeban .by{font:700 2.2vh 'Segoe UI',Arial,sans-serif;color:#86d4ff;margin-top:2.2vh}
#creeperby{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;color:#fff;
  font:min(9vh,9vw)/1 Impact,sans-serif;text-shadow:0 0 2vh #000}
#menu{flex:none;width:54vh;transform-origin:top right;box-sizing:border-box;display:none;padding:1.8vh 1.8vh 1.3vh;border-radius:2.4vh;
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
#lmenu{flex:none;width:46vh;box-sizing:border-box;display:none;padding:1.8vh 1.8vh 1.4vh;border-radius:2.4vh;
  background:var(--glass);border:var(--edge);border-top:.6vh solid #ff7ad9;box-shadow:var(--lift);color:#fff;font-family:'Segoe UI',Arial,sans-serif;
  animation:menuin .4s cubic-bezier(.2,1.3,.4,1)}
#lmenu .mh{text-align:center}
#lmenu .mh b{display:block;font:400 4.2vh/.95 var(--lucky);letter-spacing:.2vh;background:linear-gradient(90deg,#ff3b5c,#ffb020,#ffd84d,#3ecf8e,#3fd0ff,#9b6bff,#ff7ad9);
  -webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 .45vh 0 #2a0f4f) drop-shadow(0 .8vh 1.2vh rgba(0,0,0,.5))}
#lmenu .mh i{display:block;font:400 1.9vh var(--lucky);font-style:normal;letter-spacing:.1vh;color:var(--gold);margin-top:.7vh}
#lmenu .cs{display:grid;grid-template-columns:repeat(3,1fr);gap:.6vh;margin-top:1.3vh}
#lmenu .c{display:flex;align-items:center;gap:.8vh;padding:.5vh .8vh;border-radius:1vh;background:rgba(255,255,255,.07);border:.1vh solid rgba(255,255,255,.12)}
#lmenu .c i{flex:none;width:2.2vh;height:2.2vh;border-radius:50%;background:var(--s);box-shadow:0 0 1.2vh var(--s)}
#lmenu .c span{font:400 1.9vh var(--lucky);letter-spacing:.06vh}
#lmenu .x{display:flex;align-items:center;gap:1vh;margin-top:.7vh;padding:.6vh 1vh;border-radius:1vh;background:rgba(255,255,255,.07);
  border-left:.5vh solid var(--c)}
#lmenu .x b{flex:none;font:400 2vh var(--lucky);letter-spacing:.06vh;color:var(--c)}
#lmenu .x span{font:600 1.45vh/1.2 'Segoe UI',Arial,sans-serif;color:var(--muted)}
#lmenu .mf{margin-top:1vh;text-align:center;font:700 1.45vh 'Segoe UI',Arial,sans-serif;color:var(--muted)}
#lmenu .mf b{font:400 1.7vh var(--lucky);letter-spacing:.08vh;color:var(--gold)}
</style></head><body>
<div id="blind" class="fx"></div><div id="fog" class="fx"></div>
<div id="lowhp" class="fx"></div>
<div id="lidt" class="fx"></div><div id="lidb" class="fx"></div>
<div id="creeper" class="fx"><canvas id="crater"></canvas><canvas id="face"></canvas><div id="creeperby"></div></div>
<div id="dvd" class="fx"><div id="dvdlogo">DVD<small>CHAOS VIDEO</small></div></div>
<div id="fakeban" class="fx"><div class="ico">!</div><div class="ttl">__BAN_TITLE__</div><div class="ln"></div><div class="msg">__BAN_TEXT__</div><div class="ln"></div><div class="btn">CONTINUE</div><div class="by"></div></div>
<div id="bsod" class="fx"><b>:(</b><p>Your PC ran into a problem and needs to restart. We're just collecting some error info, and then we'll restart for you.</p><p>20% complete</p><small>Stop code: <span id="bsodcode">TOO_MANY_GIFTS</span></small></div>
<div id="scare" class="fx"><img alt=""><video muted playsinline></video><span class="boo"></span><div class="who"></div></div><div id="flash" class="fx"></div>
<div id="timers"></div>
<div id="lcol">
<div id="vsl" class="vs"><div class="top"><div class="pf"><span></span><img alt="" referrerpolicy="no-referrer" onerror="this.style.display='none'"></div><div class="txt"><div class="team"></div><div class="who"></div><div class="cnt"></div></div></div><div class="bar"><i></i></div><div class="sub"></div></div>
<div id="likes"><div class="t"><span class="h">LIKES</span><span class="n"></span></div><div class="bar"><i></i></div><div class="g"></div></div>
<div class="push"></div>
<div id="top"></div>
<div id="combo"><div class="t"><span>GIFT COMBO</span><span class="s"></span></div><div class="bar"><i></i></div></div>
</div>
<div id="rcol">
<div id="menu"></div>
<div id="lmenu">__LIGHTS_MENU__</div>
<div id="vsr" class="vs"><div class="top"><div class="pf"><span></span><img alt="" referrerpolicy="no-referrer" onerror="this.style.display='none'"></div><div class="txt"><div class="team"></div><div class="who"></div><div class="cnt"></div></div></div><div class="bar"><i></i></div><div class="sub"></div></div>
<div class="push"></div>
<div id="vote"></div>
</div>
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
  const v=$('vote'),room=$('rcol').clientHeight-(v.style.display==='block'?v.offsetHeight+innerHeight*.012:0);  // the vote stays under it
  el.style.zoom=Math.min(1,Math.min(innerHeight*MENU_H,room)/h,innerWidth*MENU_W/w);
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
  const L=s.battle?null:s.likes,lk=$('likes');lk.style.display=L?'block':'none';  // a 1v1 shows its own likes
  if(L){const f=n=>n.toLocaleString('en');lk.classList.toggle('party',L.party);
    lk.querySelector('.h').textContent=L.party?'LIKES GOAL HIT!':'LIKES';lk.querySelector('.n').textContent=f(L.total);
    lk.querySelector('i').style.width=(L.party?100:L.every?L.total%L.every/L.every*100:0)+'%';
    lk.querySelector('.g').textContent=L.party?'Light party!':L.every?f(L.goal-L.total)+' more to '+f(L.goal)+' = light party':'';}
  const B=s.battle;['l','r'].forEach((k,i)=>{const el=$('vs'+k),d=B&&B.sides[i];
    if(!d){el.style.display='none';return;}
    const cls='vs '+d.cls;if(el.className!==cls)el.className=cls;el.style.display='block';
    el.querySelector('.team').textContent=d.tag;el.querySelector('.who').textContent=d.name;
    el.querySelector('.cnt').textContent=d.cnt;el.querySelector('.sub').textContent=d.sub||'';el.querySelector('i').style.width=d.k*100+'%';
    el.querySelector('.pf span').textContent=d.init||'';const im=el.querySelector('.pf img');  // the first letter shows if there's no picture
    if(im.getAttribute('src')!==(d.pic||null)){if(d.pic){im.style.display='';im.src=d.pic;}else{im.removeAttribute('src');im.style.display='none';}}});
  const m=s.menu?'<div class="mh"><b>FORTNITE CHAOS</b><i>Send a gift. Wreck my game.</i></div>'
    +s.menu.map(g=>'<section style="--c:'+g.color+'"><div class="sh"><h3>'+esc(g.title)+'</h3><span></span></div><div class="g">'
      +g.items.map(i=>'<div class="it'+(i.on?' on':'')+'"><div class="ic">'+(i.icon?'<img src="'+i.icon+'">':esc(i.emoji||''))+'</div>'
        +'<div class="tx"><div class="nm">'+esc(i.name)+'</div>'+(i.desc?'<div class="ds">'+esc(i.desc)+'</div>':'')+'</div>'
        +(i.secs?'<div class="tm">'+i.secs+'</div>':'')+'</div>').join('')+'</div></section>').join('')
    +'<div class="mf">Same effect again = <b>MORE TIME</b></div>':'';
  const showMenu=m&&!s.battle?'block':'none',grew=showMenu!==$('menu').style.display||m!==lastMenu;
  if(m!==lastMenu){lastMenu=m;$('menu').innerHTML=m;}
  $('menu').style.display=showMenu;
  if(m&&grew)fitMenu();
  $('lmenu').style.display=s.lightsmenu&&!s.battle?'block':'none';  // hidden in a 1v1: it covers the RED card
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
    "__FACE__", json.dumps(CREEPER_FACE)).replace("__FC__", json.dumps(CREEPER_COLORS)).replace(
    "__LIGHTS_MENU__", LIGHTS_MENU_HTML)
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
        gift_menu_up = menu["on"] or now < menu_show["until"]
        every_lights = _minutes("lights_menu_every_minutes", 7) if LIGHTS_URL else 0
        if every_lights and now >= lights_menu_show["next"]:
            if gift_menu_up:  # never both menus at once: try again just after the gift menu
                lights_menu_show["next"] = now + 20
            else:
                lights_menu_show.update(until=now + LIGHTS_MENU_SECONDS, next=now + every_lights * 60)
        show_lights_menu = lights_menu["on"] or (now < lights_menu_show["until"] and not gift_menu_up)
        menu_list = None
        if menu["on"] or now < menu_show["until"]:
            menu_list = [{"title": title, "color": GROUP_COLORS[i % len(GROUP_COLORS)], "items": [
                {"name": _menu_name(n), "on": n in active, "emoji": MENU_INFO.get(n, ("", ""))[0],
                 "desc": MENU_INFO.get(n, ("", ""))[1], "secs": _menu_secs(n),
                 "icon": _gift_icon(GIFT_ICONS[n]) if n in GIFT_ICONS else None} for n in names]}
                for i, (title, names) in enumerate(MENU_GROUPS)]
        return {"effects": fx, "timers": timers, "banner": banner, "image": image,
                "wheel": spin, "combo": streak, "top": top, "menu": menu_list,
                "vote": voting, "likes": likes_card(now), "battle": battle_card(now), "lightsmenu": show_lights_menu, "v": OVERLAY_VERSION}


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
]
PANEL_SWATCHES = ["red", "orange", "yellow", "lime", "green", "cyan", "blue", "purple", "pink", "magenta", "white"]
PANEL_LABELS = dict(EFFECT_NAMES, random="Random chaos", wheel="Spin the wheel", chaos="Two at once",
                    menu="Show or hide gift menu",
                    topsender="Show top senders now", vote="Start a chat vote now",
                    **{"chat?user=Test&text=1": "Test chat: vote 1", "likes?count=1000": "Add 1,000 test likes"})
PANEL_COLORS = {"Controls": "#ff3b5c", "Aim + map": "#ffb020", "One-offs": "#ffb020", "Screen": "#3fd0ff",
                "Specials": "#9b6bff", "Overlay": "#3ecf8e", "Chat vote": "#3ecf8e"}

def _panel_columns():
    """The effect groups as the panel shows them: one column each, a group of one joins the group before it."""
    cols = []
    for title, names in PANEL_GROUPS:
        if cols and len(names) == 1:
            cols[-1] = (cols[-1][0], cols[-1][1] + list(names))
        else:
            cols.append((title, list(names)))
    return cols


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
/* the tap-twice confirm on the reset buttons */
button.off.sure,button.sure{background:linear-gradient(180deg,#ffd84d,#e0a800);color:#2a0f4f;box-shadow:0 3px 0 #8a6400}
/* status dots: TikTok (BetterTok), Discord, Lights, Hooks */
.dots{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;flex:none;margin:10px 0}
.dot{display:flex;align-items:center;gap:5px;padding:5px 9px;border-radius:99px;background:var(--card);border:1px solid var(--line);
  font-weight:700;font-size:12px;color:var(--muted);white-space:nowrap}
.dot::before{content:'';width:9px;height:9px;border-radius:50%;background:#6b6488}
.dot.ok::before{background:var(--ok)}.dot.wait::before{background:var(--gold)}.dot.bad::before{background:var(--accent)}
.dot.bad{color:#fff;border-color:var(--accent)}
/* the cards along the bottom: Lights, Likes, Overlay + chat */
.dock{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:8px;margin-top:22px}
.card{min-width:0;display:flex;flex-direction:column;gap:8px;padding:10px 12px;border-radius:16px;background:var(--card);
  border:1px solid var(--line);border-top:4px solid var(--c)}
.ch{display:flex;align-items:center;gap:8px;min-width:0}
.ch h2{font-size:20px;flex:none}
.ch .big{margin-left:auto;font:400 24px/1 var(--lucky);color:var(--gold)}
.card .row{flex:1;min-height:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));grid-auto-rows:minmax(0,1fr);gap:6px}
.card .row button{justify-content:center;text-align:center;padding:6px 8px;border-left-width:1px;border-radius:12px;
  font:400 15px/1.1 var(--lucky);letter-spacing:.4px;min-height:40px}
.seg{display:flex;margin-left:auto;border-radius:10px;overflow:hidden;border:1px solid var(--line)}
.seg button{border:0;border-radius:0;padding:6px 11px;background:transparent;font-weight:700;font-size:13px;color:var(--muted)}
.seg button.on{background:var(--c);color:#14092b}
.sw{flex:1;min-height:0;display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:minmax(0,1fr);gap:6px}
.sw button{justify-content:center;padding:0;border:2px solid rgba(255,255,255,.25);border-radius:12px;background:var(--s);min-height:34px;
  font:400 11px var(--lucky);letter-spacing:0;color:#14092b;text-shadow:0 1px 0 rgba(255,255,255,.35);overflow:hidden}
.sw button.rb{background:linear-gradient(90deg,#ff3b5c,#ffb020,#ffd84d,#3ecf8e,#3fd0ff,#9b6bff,#ff7ad9);color:#fff;text-shadow:0 1px 2px #000}
.sw button.hit,.card .row button.hit{outline:3px solid #fff;outline-offset:1px}
.lbar{height:12px;border-radius:6px;background:rgba(255,255,255,.12);overflow:hidden}
.lbar i{display:block;height:100%;width:0;border-radius:6px;background:linear-gradient(90deg,#ff3b8d,var(--gold));transition:width .4s}
.lgoal{color:var(--muted);font-weight:700;font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
button.strip{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:flex;align-items:center;justify-content:center;gap:8px}
.strip .sd{flex:none;width:14px;height:14px;border-radius:50%;box-shadow:0 0 8px currentColor,inset 0 0 0 1px rgba(255,255,255,.5)}
button.strip.ok{border-color:var(--ok);color:var(--ok)}
button.strip.wait{border-color:var(--gold);color:var(--gold)}
button.strip.bad{border-color:var(--accent);color:var(--accent)}
/* Lights card: colours and actions on the left; live view, switches and the strip on the right */
.card.lights{display:grid;grid-template-columns:minmax(0,1fr) minmax(170px,36%);gap:10px}
.lmain,.lside{min-width:0;min-height:0;display:flex;flex-direction:column;gap:8px}
.card .row.lact{flex:none;grid-template-columns:repeat(4,1fr)}
.card .row button.lampb.on{background:linear-gradient(180deg,#fff1b8,#ffd84d);color:#3a2a00;border-color:#ffe27a}
.card .row button.warm{background:linear-gradient(180deg,#ffcf8a,#ff9f43);color:#3a1a00;border-color:#ffb86b}
.now{flex:none;display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
.bulb{min-width:0;display:flex;flex-direction:column;align-items:center;gap:3px;padding:5px 2px;border-radius:12px;background:rgba(0,0,0,.25);
  border:1px solid var(--line);font-weight:700;font-size:11.5px;color:var(--muted);white-space:nowrap}
.bulb i{width:22px;height:22px;border-radius:50%;background:#2b2440;border:2px solid rgba(255,255,255,.18)}
.bulb.on i{border-color:rgba(255,255,255,.6);box-shadow:0 0 12px var(--g,transparent)}
.bulb.gone{opacity:.45}
.fxs{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:minmax(0,1fr);gap:6px}
.lside button{min-height:0;justify-content:center;text-align:center;padding:6px 8px;border-left-width:1px;border-radius:12px;font:400 15px/1.1 var(--lucky);letter-spacing:.4px}
.lside button.tg{flex-direction:row;justify-content:space-between;gap:6px;padding:4px 10px}
.tg span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tg i{flex:none}
.tg .tic{flex:none;font:400 30px/1 'Segoe UI Emoji','Noto Color Emoji',sans-serif}
.lside .fxs button.tg{position:relative;flex-direction:column;justify-content:center;align-items:center;gap:5px;padding:4px}
.fxs .tg span{display:none}
#f-music.on i[data-bpm]::after{content:attr(data-bpm)}
.sbr{flex:none;display:flex;align-items:center;gap:8px;padding:2px 4px;color:var(--muted);font:700 12px/1 'Segoe UI',Arial,sans-serif}
.sbr b{font:400 18px/1 'Segoe UI Emoji','Noto Color Emoji',sans-serif}
.sbr input{flex:1;min-width:0;height:28px;accent-color:#ff7ad9}
.sbr span{min-width:38px;text-align:right}
.tg i{font:700 11px/1 'Segoe UI',Arial,sans-serif;padding:3px 9px;border-radius:99px;background:rgba(255,255,255,.12);color:var(--muted)}
.tg i::after{content:'OFF'}
.tg.on{border-color:var(--ok);background:rgba(62,207,142,.14)}
.tg.on i{background:var(--ok);color:#06281a}.tg.on i::after{content:'ON'}
.tg.dim{opacity:.45}
#f-fx{grid-column:1/-1}  /* the master switch across the top, the four features under it */
.lside button.strip{flex:none;min-height:42px}
.lside button.hit{outline:3px solid #fff;outline-offset:1px}
.lside button,.card .row button,.sw button{overflow:hidden}  /* a box made very small cuts its words off instead of piling them up */
@media (max-height:900px),(max-width:1100px),(pointer:coarse){
  .dots{gap:4px}.dot{padding:4px 8px;font-size:11.5px}
  .likes .row{grid-template-columns:repeat(3,1fr)}
  .dock{height:clamp(150px,34%,240px)}
  .card{overflow:hidden}
  .chat .row{grid-template-columns:1fr 1fr}
  .sw button,.card .row button{min-height:0}
  .lights .row button{min-height:30px}
  .dock{flex:none;margin:0}
  .card{padding:8px 10px;gap:6px}
  .ch h2{display:block;font-size:17px}.ch .big{font-size:20px}
}
@media (max-width:900px){
  .dock{grid-template-columns:1fr 1fr;height:auto;flex:none}
  .dock .lights{grid-column:1/-1}
  .sw{grid-template-columns:repeat(12,1fr)}
}
@media (max-width:640px){
  .dock{grid-template-columns:1fr}
  .sw{grid-template-columns:repeat(6,1fr)}
}
@media (pointer:coarse),(hover:none){
  .lbar i{transition:none}
}
/* big screens: the tab row only carries the status line */
.tabs>button{display:none}
.tabs{margin-bottom:14px}
@media (max-height:900px),(max-width:1100px),(pointer:coarse){
  .tabs{margin:0;flex:none;display:flex}
  .dots{margin:0}
  .top{flex-wrap:wrap}
}
/* All-in-one layout on tablets and short windows: the Jumpscares column is narrow and stops at the top of the
   bottom cards, which run the full width underneath it. Lights gets half of that row. main becomes an invisible
   wrapper so its parts sit straight in the page grid. (The tab layout below overrides all of this.) */
@media (max-height:900px),(max-width:1100px),(pointer:coarse){
  .app{display:grid;height:100%;min-height:0;grid-template-columns:clamp(170px,17vw,215px) minmax(0,1fr);
    grid-template-rows:auto auto minmax(0,1fr) clamp(190px,40%,340px);gap:8px 10px;padding:0 10px 8px 0}
  .app>main{display:contents}
  aside{grid-column:1;grid-row:1/4;width:auto;height:auto;min-height:0;position:static;border-bottom:1px solid var(--line);
    border-radius:0 0 16px 0}
  .top{grid-column:2;grid-row:1;padding-top:8px}
  .tabs{grid-column:2;grid-row:2}
  .groups{grid-column:2;grid-row:3}
  .dock{grid-column:1/-1;grid-row:4;height:auto;min-height:0;padding-left:10px;grid-template-columns:2fr 1fr 1fr}
  aside .tog{font-size:12px}
  input{width:100px}
}
/* Short or narrow screens (the Galaxy Tab S4 is 853x461 in landscape, less with the browser bar): one page at a
   time behind tabs, so every button stays big. A slim top bar, then the tabs with the status beside them, then
   the page. main and .dock become invisible wrappers, so their parts sit straight in one grid. */
@media (max-height:620px),(max-width:900px){
  html,body{height:100%;min-height:0;overflow:hidden}
  .app{display:grid;height:100%;min-height:0;grid-template-columns:1fr 1fr;grid-template-rows:auto auto minmax(0,1fr);
    gap:6px;padding:6px 8px}
  .app>main,.dock{display:contents}
  .top{grid-column:1/-1;grid-row:1;display:flex;flex-wrap:nowrap;align-items:center;gap:8px;min-width:0}
  h1{font-size:21px;white-space:nowrap}h1 br{display:none}
  .bar{flex-wrap:nowrap;gap:6px}
  input{width:88px;padding:6px 8px}
  .empty{grid-column:1/-1}
  button.off{padding:7px 12px;font-size:15px}
  button.fs{padding:6px 10px;font-size:15px}.fst{display:none}
  .legend{display:none}
  /* the status pills may wrap to two rows: on one row Lights and Hooks ran off the right edge at 853px */
  .dots{margin-left:auto;flex:0 1 auto;min-width:0;flex-wrap:wrap;justify-content:flex-end;gap:4px;row-gap:3px}
  .dot{padding:4px 8px;font-size:11.5px}
  .tabs{grid-column:1/-1;grid-row:2;display:flex;gap:6px;align-items:stretch;min-width:0}
  .tabs>button{display:flex;flex:none;justify-content:center;padding:6px 14px;border-radius:12px;border-left-width:1px;
    font:400 16px/1 var(--lucky);letter-spacing:.5px;color:var(--muted)}
  .tabs>button.on{background:var(--c);border-color:var(--c);color:#14092b}
  .tn{min-width:20px;padding:1px 6px;border-radius:99px;background:var(--accent);color:#fff;font:700 12px/1.3 'Segoe UI',Arial,sans-serif;text-align:center}
  #status{flex:1;min-width:0;min-height:0;display:flex;align-items:center;padding:4px 12px;font-size:13px;
    white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left}
  .groups,aside,.lights{grid-column:1/-1}
  .likes{grid-column:1}.chat{grid-column:2}
  .groups,aside,.card{grid-row:3;min-height:0;margin:0}
  body:not([data-tab=fx]) .groups,body:not([data-tab=js]) aside,body:not([data-tab=lights]) .lights,
  body:not([data-tab=more]) .likes,body:not([data-tab=more]) .chat{display:none}
  /* Effects: 24 buttons, 6 across in landscape */
  .groups{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));grid-auto-rows:minmax(0,1fr);gap:6px;overflow:hidden}
  .groups button{padding:6px 10px}
  .tx b{font-size:clamp(15px,3.6vmin,20px)}
  .groups button small{font-size:clamp(11px,2.6vmin,13.5px)}
  /* Lights: big swatches */
  .card{padding:10px 12px;gap:8px;overflow:hidden}
  .ch h2{font-size:20px}.ch .big{font-size:30px}
  .seg button{padding:8px 16px;font-size:14px}
  .sw{grid-template-columns:repeat(6,1fr);gap:8px}
  .sw button{font-size:14px}
  .lights .row{flex:none;height:54px}
  .card.lights{grid-template-columns:minmax(0,1fr) 300px;gap:12px}
  .bulb{font-size:12.5px}.bulb i{width:26px;height:26px}
  .lside button{font-size:16px}.lside button.strip{min-height:52px;font-size:17px}
  .lside button.tg{flex-direction:column;justify-content:center}
  .card .row button{font-size:17px;min-height:0}
  .likes .row{grid-template-columns:repeat(3,1fr)}
  .chat .row{grid-template-columns:1fr 1fr}
  .lbar{height:18px;border-radius:9px}.lgoal{font-size:14px}
  /* Jumpscares: the sidebar becomes a full page, people in columns */
  aside{width:auto;height:auto;position:static;padding:10px 12px;border:1px solid var(--line);border-radius:16px;background:var(--card)}
  #jslist{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));align-content:start}
  aside .tog{font-size:13.5px}
  aside button.off{align-self:flex-end;min-width:240px}
}
/* Rearranged by hand (hold + drag, pinch): every box sits where it was put, in % of the screen. Not in the tab
   layout (small screens), which ignores all of this. */
html.custom,html.custom body{height:100%;min-height:0;overflow:hidden}
html.custom .app{display:block;position:relative;height:100%;min-height:0;padding:0}
html.custom .app>main,html.custom .dock{display:contents}
html.custom [data-block]{position:absolute;margin:0;min-width:0;min-height:0;max-width:none;overflow:hidden}
html.custom aside{border:1px solid var(--line);border-radius:16px}
html.custom [data-block]{background:linear-gradient(var(--card),var(--card)),var(--solid,#1d0e3c)}  /* solid, so boxes moved on top of each other don't show through */
html.custom .top,html.custom .tabs{border-radius:14px}
html.custom .top{padding:4px 6px}
/* A saved layout on a big screen: every box keeps the size it was given, so its insides squeeze to fit it like on
   the tablet, instead of running off the end (the effects box used to cut off Screen and Specials): a one-line
   title with the status dots beside it, effects in colour-coded columns, and card buttons in even rows. */
@media (min-height:901px) and (min-width:1101px) and (pointer:fine){
  html.custom .top{display:flex;flex-wrap:wrap;align-items:center;align-content:center;gap:8px 12px;padding:8px 12px}
  html.custom header{margin:0;text-align:left}
  html.custom h1{font-size:clamp(26px,4vh,40px);line-height:.95;white-space:nowrap}html.custom h1 br{display:none}
  html.custom p.sub{display:none}
  html.custom .bar{margin:0;flex-wrap:nowrap;gap:6px}
  html.custom .bar label{position:absolute;left:-9999px}
  html.custom .dots{margin:0}
  html.custom .legend{display:grid;grid-template-columns:auto auto;gap:4px 10px;font:700 12px/1 'Segoe UI',Arial,sans-serif;color:var(--muted)}
  html.custom .legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
  html.custom .tabs{display:flex;margin:0;padding:6px}
  html.custom #status{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}
  html.custom .groups{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));grid-auto-rows:minmax(0,1fr);gap:7px;padding:8px}
  html.custom .groups .grid{display:contents}html.custom .groups .sh{display:none}
  html.custom .groups button{padding:4px 12px;border-radius:12px;border-left-width:6px;min-height:0;overflow:hidden}
  html.custom .groups .ic{display:none}
  html.custom .groups .tx b,html.custom .groups button small{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;white-space:normal}
  html.custom .groups .tx b{font-size:clamp(15px,2vh,20px);line-height:1.05}
  html.custom .groups button small{font-size:clamp(11.5px,1.4vh,14px);line-height:1.2;margin-top:2px}
  html.custom .groups button small code{display:none}
  html.custom .card .row button{min-height:0}
  html.custom .likes .row{grid-template-columns:repeat(3,1fr)}
  html.custom .chat .row{grid-template-columns:1fr 1fr}
}
#relay,#savelay{display:none}html.custom #relay,html.custom #savelay{display:flex}
html.hassaved #relay{display:flex}  /* a saved layout to go back to, even from the starting one */
#savelay.done{background:#3ecf8e;color:#08261a}
html.custom [data-block].snapping{transition:left .15s,top .15s,width .15s,height .15s}
[data-block].moving{outline:3px dashed var(--gold);outline-offset:-3px;z-index:999!important}
button.dragging{outline:3px dashed var(--gold)!important;outline-offset:1px;opacity:.75}
#holdbtn.held{background:#f59e0b!important;border-color:#f59e0b!important;color:#1c1203!important;font-weight:700}
#toast{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);padding:8px 18px;border-radius:99px;background:rgba(0,0,0,.85);
  border:1px solid var(--gold);color:#fff;font-weight:700;font-size:14px;display:none;z-index:1000;pointer-events:none;white-space:nowrap}
#toast.on{display:block}
/* the browser mustn't scroll or zoom the page while a finger moves or pinches a box (the jumpscare list still scrolls) */
@media (min-height:621px) and (min-width:901px){
  .app{touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
  #jslist{touch-action:pan-y}
}
/* portrait: Likes and chat stack, and the top bar drops its title */
@media (max-width:640px){
  .likes,.chat{grid-column:1/-1}
  .likes{grid-row:3}.chat{grid-row:4}
  .card.lights{grid-template-columns:1fr;grid-template-rows:minmax(0,1.3fr) minmax(0,1fr)}
  body[data-tab=more] .app{grid-template-rows:auto auto minmax(0,1fr) minmax(0,1fr)}
  header{display:none}
  .top{flex-wrap:wrap}.dots{margin-left:0;width:100%;justify-content:space-between}
  .tabs{flex-wrap:wrap}#status{flex-basis:100%}
  .tabs>button{flex:1;padding:8px 6px}
}
/* Stream Companion: in the top bar on big screens, at the end of the tabs on the tablet (the top bar is full there) */
@media (max-height:620px),(max-width:900px){
  #compbtn{display:none}
  .tabs>button.compgo{color:#14092b;background:var(--c);border-color:var(--c)}
}
/* It opens over the panel in a frame: switching is instant, and the panel keeps running underneath (lights, the
   strip, fullscreen). The badge: people waiting for a hello (gold when someone's gift needs a thank-you). */
#compframe{position:fixed;inset:0;width:100%;height:100%;border:0;z-index:2000;display:none;background:#130a2e}
html.comp #compframe{display:block}
html.comp .app{display:none!important}
.cbadge{min-width:18px;padding:1px 6px;border-radius:99px;background:var(--accent);color:#fff;font:700 12px/1.3 'Segoe UI',Arial,sans-serif;text-align:center}
.cbadge.gold{background:var(--gold);color:#2a0f4f}
button.compalert{border-color:var(--accent)!important;background:linear-gradient(180deg,#ff5573,#e0263f)!important;color:#fff!important;
  box-shadow:0 0 0 2px var(--accent)!important}  /* the stream has a problem: hard to miss */
/* ===== Panel styles (15 Dec 2026): Neon arcade (default), Glass, Bold flat. The Style button cycles them; the
   choice is saved on each device and shared with the tablet's Lights page. Only colours, borders and fonts change
   here: the layout, tabs and hand-made layouts above are untouched. No blur or animation on touch screens (the
   tablet froze with heavy effects before). ===== */
html[data-theme] button.fs#themebtn{display:flex}
html[data-theme] .groups button,html[data-theme] .card .row button,html[data-theme] .lside button,html[data-theme] .tabs>button,
html[data-theme] .bar button.fs{transition:background .12s,transform .08s}
html[data-theme] .groups button:active,html[data-theme] .card .row button:active,html[data-theme] .lside button:active{transform:scale(.97)}
html[data-theme] .tx b{letter-spacing:.6px}
html[data-theme] .legend{display:none}

/* ---------- Neon arcade: near-black, a faint grid, each section glowing in its own colour ---------- */
html[data-theme=neon]{--bg1:#07040f;--bg2:#0c0620;--card:rgba(17,10,38,.92);--solid:#0f0922;--line:rgba(170,130,255,.16);--muted:#a99fd2;
  --btn:#140c2c;--accent:#ff2e74;--gold:#ffe14d;--ok:#2cf5a0}
html[data-theme=neon] body,html[data-theme=neon] body:not(#x){background:
  linear-gradient(rgba(140,100,255,.06) 1px,transparent 1px) 0 0/36px 36px,
  linear-gradient(90deg,rgba(140,100,255,.06) 1px,transparent 1px) 0 0/36px 36px,
  radial-gradient(1100px 420px at 50% -8%,rgba(255,46,180,.22),transparent 70%),
  radial-gradient(900px 500px at 50% 110%,rgba(60,140,255,.16),transparent 70%),#07040f}
html[data-theme=neon] h1{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#fff;filter:none;
  text-shadow:0 0 4px #fff,0 0 12px #ff2ed1,0 0 26px #ff2ed1}
html[data-theme=neon] h2{text-shadow:0 0 10px color-mix(in srgb,var(--c) 70%,transparent)}
html[data-theme=neon] aside{background:rgba(9,5,22,.94);border-color:rgba(255,225,77,.18)}
html[data-theme=neon] aside h3{text-shadow:0 0 10px rgba(255,225,77,.6)}
html[data-theme=neon] .card,html[data-theme=neon] #status,html[data-theme=neon] .who{background:var(--card)}
html[data-theme=neon] .card{border:1px solid color-mix(in srgb,var(--c) 35%,transparent);border-top:2px solid var(--c);
  box-shadow:0 0 22px -10px var(--c),inset 0 1px 0 rgba(255,255,255,.04)}
html[data-theme=neon] .groups button{background:var(--btn);border:1px solid color-mix(in srgb,var(--c) 38%,transparent);
  border-left:1px solid color-mix(in srgb,var(--c) 38%,transparent);box-shadow:inset 4px 0 0 var(--c)}
html[data-theme=neon] .groups .tx b{color:color-mix(in srgb,var(--c) 70%,#fff);text-shadow:0 0 10px color-mix(in srgb,var(--c) 45%,transparent)}
html[data-theme=neon] .groups button:active{background:color-mix(in srgb,var(--c) 28%,var(--btn))}
html[data-theme=neon] .card .row button:not(.warm):not(.lampb.on),html[data-theme=neon] .lside button{background:var(--btn);
  border:1px solid color-mix(in srgb,var(--c) 40%,transparent)}
html[data-theme=neon] .card .row button:not(.warm):not(.lampb.on):active,html[data-theme=neon] .lside button:active{background:color-mix(in srgb,var(--c) 28%,var(--btn))}
html[data-theme=neon] .tg.on{border-color:var(--ok)!important;background:rgba(44,245,160,.12)!important;box-shadow:0 0 16px -6px var(--ok)}
html[data-theme=neon] button.off{background:linear-gradient(180deg,#ff3f86,#e0115e);box-shadow:0 0 18px -6px #ff2e74,0 3px 0 #7a0a35}
html[data-theme=neon] .bar button.fs,html[data-theme=neon] .tabs>button,html[data-theme=neon] .dot{background:#120b28;border-color:rgba(170,130,255,.22)}
html[data-theme=neon] .tabs>button.on{background:var(--c);color:#0b0618;box-shadow:0 0 16px -4px var(--c)}
html[data-theme=neon] .dot.ok{border-color:rgba(44,245,160,.4)}
html[data-theme=neon] .lbar i{box-shadow:0 0 12px #ff3b8d}

/* ---------- Glass: frosted cards over a bright colour wash ---------- */
html[data-theme=glass]{--bg1:#2b1260;--bg2:#1a2a6e;--card:rgba(255,255,255,.13);--solid:#3b2a78;--line:rgba(255,255,255,.26);
  --muted:rgba(255,255,255,.78);--btn:rgba(255,255,255,.12);--accent:#ff4f7b;--gold:#ffe58a;--ok:#4ff0b0}
html[data-theme=glass] body,html[data-theme=glass] body:not(#x){background:
  radial-gradient(55% 65% at 8% 12%,#ff5fc0 0,transparent 62%),radial-gradient(55% 60% at 92% 18%,#4f8dff 0,transparent 62%),
  radial-gradient(60% 70% at 70% 105%,#8a4dff 0,transparent 62%),radial-gradient(50% 60% at 10% 100%,#ff9a5a 0,transparent 60%),
  linear-gradient(160deg,#3a1677,#1d2f7a)}
html[data-theme=glass] h1{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#fff;filter:none;
  text-shadow:0 2px 14px rgba(40,0,90,.45)}
html[data-theme=glass] h2{color:#fff;text-shadow:0 1px 8px rgba(30,0,70,.35)}
html[data-theme=glass] .sh span{background:linear-gradient(90deg,rgba(255,255,255,.7),transparent)}
html[data-theme=glass] aside,html[data-theme=glass] .card,html[data-theme=glass] #status,html[data-theme=glass] .who,html[data-theme=glass] .dot{
  background:var(--card);border:1px solid var(--line);box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 10px 30px -18px rgba(20,0,60,.6)}
html[data-theme=glass] .card{border-radius:22px}
html[data-theme=glass] aside{border-radius:0 0 22px 0}
html[data-theme=glass] aside h3{color:#fff}
html[data-theme=glass] .groups button,html[data-theme=glass] .card .row button:not(.warm):not(.lampb.on),html[data-theme=glass] .lside button,
html[data-theme=glass] .bar button.fs,html[data-theme=glass] .tabs>button,html[data-theme=glass] .seg{background:var(--btn);border:1px solid rgba(255,255,255,.24);
  border-radius:16px;box-shadow:inset 0 1px 0 rgba(255,255,255,.3)}
html[data-theme=glass] .groups button{box-shadow:inset 0 1px 0 rgba(255,255,255,.3),inset 0 -4px 0 color-mix(in srgb,var(--c) 85%,transparent)}
html[data-theme=glass] .groups button:active,html[data-theme=glass] .card .row button:active,html[data-theme=glass] .lside button:active{background:rgba(255,255,255,.26)}
html[data-theme=glass] .tabs>button.on,html[data-theme=glass] .seg button.on{background:rgba(255,255,255,.9);color:#2a1060}
html[data-theme=glass] .tg.on{background:rgba(79,240,176,.25)!important;border-color:rgba(79,240,176,.8)!important}
html[data-theme=glass] button.off{background:linear-gradient(180deg,rgba(255,95,135,.95),rgba(230,40,90,.95));border:1px solid rgba(255,255,255,.35);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.4)}
html[data-theme=glass] .sw button{border-color:rgba(255,255,255,.55);border-radius:16px}
@media (pointer:fine){html[data-theme=glass] .card,html[data-theme=glass] aside{backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}}

/* ---------- Bold flat: solid colour blocks, chunky tiles, like a game menu ---------- */
html[data-theme=flat]{--bg1:#1b1140;--bg2:#1b1140;--card:#2a1d5c;--solid:#2a1d5c;--line:transparent;--muted:#c7bdf0;--btn:#3a2a78;
  --accent:#ff3b5c;--gold:#ffd84d;--ok:#3ee08f}
html[data-theme=flat] body,html[data-theme=flat] body:not(#x){background:#1b1140}
html[data-theme=flat] h1{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:var(--gold);filter:none;
  text-shadow:0 3px 0 #ff3b8d,0 6px 0 #6b1fd1}
html[data-theme=flat] aside{background:#241852;border:0}
html[data-theme=flat] .card{border:0;border-radius:20px;box-shadow:0 5px 0 #120a2c}
html[data-theme=flat] .card .ch h2{display:inline-block;padding:3px 12px 1px;border-radius:10px;background:var(--c);color:#170b33}
html[data-theme=flat] #status,html[data-theme=flat] .who,html[data-theme=flat] .dot{background:#2a1d5c;border:0}
html[data-theme=flat] .groups button{background:var(--c);border:0;color:#170b33;border-radius:16px;box-shadow:0 4px 0 color-mix(in srgb,var(--c) 50%,#000)}
html[data-theme=flat] .groups button small{color:rgba(23,11,51,.78)}
html[data-theme=flat] .groups button:active{transform:translateY(3px);box-shadow:0 1px 0 color-mix(in srgb,var(--c) 50%,#000)}
html[data-theme=flat] .card .row button:not(.warm):not(.lampb.on){background:var(--c);border:0;color:#170b33;border-radius:14px;
  box-shadow:0 4px 0 color-mix(in srgb,var(--c) 50%,#000)}
html[data-theme=flat] .lside button{background:var(--btn);border:0;border-radius:14px;box-shadow:0 4px 0 #160d33}
html[data-theme=flat] .card .row button:active,html[data-theme=flat] .lside button:active{transform:translateY(3px)}
html[data-theme=flat] .tg.on{background:var(--ok)!important;color:#08281a}
html[data-theme=flat] .tg.on i{background:#08281a;color:var(--ok)}
html[data-theme=flat] .bar button.fs,html[data-theme=flat] .tabs>button{background:var(--btn);border:0;box-shadow:0 3px 0 #160d33}
html[data-theme=flat] .tabs>button.on{background:var(--c);color:#170b33}
html[data-theme=flat] button.off{background:#ff3b5c;border:0;box-shadow:0 4px 0 #9a1430}
html[data-theme=flat] .sw button{border:0;border-radius:14px;box-shadow:0 4px 0 rgba(0,0,0,.35)}
html[data-theme=flat] .seg{border:0;background:#3a2a78}
/* ===== Layout (16 Dec 2026): effects in a labelled column per group with icon tiles, the lights as a room of orbs
   (tap Left/Right/Strip to choose where colours go, tap Lamp to switch it), round colour swatches, a ring round the
   like count, and icon tiles for the overlay buttons. Prefixed html[data-theme] so it wins over the older rules. ===== */
html[data-theme] .groups{display:flex;flex-direction:column;gap:16px}
html[data-theme] .grp{min-width:0;display:flex;flex-direction:column;gap:8px}
html[data-theme] .grp h3{display:flex;align-items:center;gap:8px;margin:0;font:400 22px/1 var(--lucky);letter-spacing:1px;text-transform:uppercase;color:var(--c)}
html[data-theme] .grp h3 span{padding:2px 7px;border-radius:99px;background:color-mix(in srgb,var(--c) 22%,transparent);font:800 11px/1.3 'Segoe UI',Arial,sans-serif;color:var(--c)}
html[data-theme] .gb{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}
html[data-theme] .gb .ic{background:color-mix(in srgb,var(--c) 22%,transparent)}
html[data-theme=flat] .gb .ic{background:rgba(0,0,0,.16)}
html[data-theme] .card .row button .bi{display:block;font:400 22px/1 'Segoe UI Emoji','Noto Color Emoji',sans-serif;margin-bottom:4px}
html[data-theme] .chat .row button{flex-direction:column;gap:0}
/* the room: one orb per light */
html[data-theme] .room{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;flex:none}
html[data-theme] .room button.bulb{position:relative;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:58px;padding:6px 2px;
  border:1px solid var(--line);border-radius:14px;background:rgba(0,0,0,.22);font:700 12px/1 'Segoe UI',Arial,sans-serif;color:var(--muted);letter-spacing:0}
html[data-theme] .room .bulb i{width:28px;height:28px}
html[data-theme] .room button.pick{border:2px solid var(--c);color:var(--text);background:color-mix(in srgb,var(--c) 14%,rgba(0,0,0,.22))}
html[data-theme] .room button.pick::after{content:'\\2713';position:absolute;top:4px;right:5px;width:15px;height:15px;border-radius:50%;background:var(--c);
  color:#14092b;font:900 10px/15px 'Segoe UI',Arial,sans-serif;text-align:center}
html[data-theme] .room .lampo{border-style:dashed}
html[data-theme=flat] .room button.bulb{background:var(--btn);border:0;box-shadow:0 4px 0 #160d33}
html[data-theme=flat] .room button.pick{box-shadow:0 0 0 3px var(--c),0 4px 0 #160d33}
html[data-theme] .ch .to{margin-left:auto;color:var(--muted);font:700 12px 'Segoe UI',Arial,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* round swatches */
html[data-theme] .sw{grid-auto-rows:auto;align-content:center;justify-items:center;gap:8px 6px}
html[data-theme] .sw button{width:min(100%,84px);height:auto;min-height:0;aspect-ratio:1;border-radius:50%;padding:0}
html[data-theme] .sw button.rb{font-size:9px}
html[data-theme=neon] .sw button{box-shadow:0 0 16px -5px var(--s)}
html[data-theme] .card .row.lact{grid-template-columns:repeat(4,1fr)}
/* likes: a ring that fills towards the next light party */
html[data-theme] .lbar{display:none}
html[data-theme] .ring{flex:1 1 0;min-height:64px;max-height:150px;aspect-ratio:1;align-self:center;border-radius:50%;padding:7px;
  background:conic-gradient(var(--c) calc(var(--p,0)*1%),rgba(255,255,255,.1) 0)}
html[data-theme=neon] .ring{box-shadow:0 0 22px -6px var(--c)}
html[data-theme] .ring>div{width:100%;height:100%;border-radius:50%;background:var(--solid,#1d0e3c);display:flex;flex-direction:column;align-items:center;justify-content:center}
html[data-theme] .ring b{font:400 clamp(18px,3.4vmin,30px)/1 var(--lucky);color:var(--gold)}
html[data-theme] .ring small{color:var(--muted);font-weight:700;font-size:11px}
html[data-theme] .lgoal{text-align:center}
html[data-theme] .likes .row.lk3{flex:none;grid-template-columns:repeat(3,1fr);grid-auto-rows:auto}
html[data-theme] .likes .row.lk3 button{min-height:38px;font-size:13.5px}
/* tablets, short windows and hand-made layouts: the effect groups side by side, buttons filling each column */
@media (max-height:900px),(max-width:1100px),(pointer:coarse){
  html[data-theme] .groups{flex-direction:row;gap:8px;overflow:hidden}
  html[data-theme] .grp{flex:var(--n3) 1 0;gap:5px;padding:7px;border-radius:14px;background:color-mix(in srgb,var(--c) 7%,transparent);
    border:1px solid color-mix(in srgb,var(--c) 28%,transparent)}
  html[data-theme] .grp h3{font-size:15px}
  html[data-theme] .gb{flex:1;min-height:0;grid-auto-flow:column;grid-template-columns:none;grid-template-rows:repeat(3,minmax(0,1fr));grid-auto-columns:minmax(0,1fr);gap:6px}
  html[data-theme] .gb button{flex-direction:column;align-items:flex-start;justify-content:center;gap:3px;padding:5px 7px;min-height:0;container-type:size}
  html[data-theme] .gb .ic{display:grid;width:26px;height:26px;border-radius:8px;font-size:15px}
  html[data-theme] .gb .tx{width:100%}
  html[data-theme] .gb .tx b{font-size:clamp(12.5px,1.9vmin,18px);letter-spacing:.2px}
  html[data-theme] .gb button small{display:none}
  @container (min-height:84px){html[data-theme] .gb button small{display:-webkit-box}}
  @container (max-height:52px){html[data-theme] .gb .ic{display:none}}
}
html.custom[data-theme] .groups{display:flex}
html.custom[data-theme] .groups{flex-direction:row;gap:8px;overflow:hidden}
html.custom[data-theme] .grp{flex:var(--n3) 1 0;gap:5px;padding:7px;border-radius:14px;background:color-mix(in srgb,var(--c) 7%,transparent);
    border:1px solid color-mix(in srgb,var(--c) 28%,transparent)}
html.custom[data-theme] .grp h3{font-size:15px}
html.custom[data-theme] .gb{flex:1;min-height:0;grid-auto-flow:column;grid-template-columns:none;grid-template-rows:repeat(3,minmax(0,1fr));grid-auto-columns:minmax(0,1fr);gap:6px}
html.custom[data-theme] .gb button{flex-direction:column;align-items:flex-start;justify-content:center;gap:3px;padding:5px 7px;min-height:0;container-type:size}
html.custom[data-theme] .gb .ic{display:grid;width:26px;height:26px;border-radius:8px;font-size:15px}
html.custom[data-theme] .gb .tx{width:100%}
html.custom[data-theme] .gb .tx b{font-size:clamp(12.5px,1.9vmin,18px);letter-spacing:.2px}
html.custom[data-theme] .gb button small{display:none}
  @container (min-height:84px){html[data-theme] .gb button small{display:-webkit-box}}
  @container (max-height:52px){html[data-theme] .gb .ic{display:none}}

@container (max-width:112px){html[data-theme] .gb .tx b{font-size:12px;letter-spacing:0}}
@container (max-width:96px){html[data-theme] .gb .tx b{font-size:10.5px}html[data-theme] .gb button{padding:5px 5px}}
/* hand-made layouts on the tablet: the top bar's buttons show just their icons, so they all fit */
@media (max-height:900px),(max-width:1100px),(pointer:coarse){html.custom .bar .fst{display:none}html.custom .bar button.fs{padding:7px 10px}}
/* tab layout (small screens): four rows a column, the descriptions back */
@media (max-height:620px),(max-width:900px){
  html[data-theme] .grp{flex:var(--n4) 1 0}
  html[data-theme] .gb{grid-template-rows:repeat(4,minmax(0,1fr))}
}
@media (max-width:640px){
  html[data-theme] .groups{flex-direction:column;overflow:auto}
  html[data-theme] .grp{flex:none}
  html[data-theme] .gb{grid-auto-flow:row;grid-template-columns:1fr 1fr;grid-template-rows:none;grid-auto-rows:58px}
}
.sbt{display:none}
/* ===== Pro (16 Dec 2026, the default): styled like a finished desktop app. A branded header (logo tile + name),
   raised panels, a violet-to-blue brand gradient for anything active, tinted tiles and icon chips in each
   group's colour, and real on/off switches. One font (the system sans), no arcade lettering. Layout, tabs and
   hand-made layouts are untouched. ===== */
html[data-theme=pro]{--bg1:#0b0e14;--bg2:#0b0e14;--card:#131823;--solid:#131823;--btn:#1a2130;--btnh:#222b3d;--line:rgba(255,255,255,.07);
  --line2:rgba(255,255,255,.12);--text:#eef1f7;--muted:#8e98ad;--b1:#8b5cf6;--b2:#3b82f6;--brand:linear-gradient(135deg,#8b5cf6,#3b82f6);
  --accent:#f43f5e;--gold:#fcd34d;--ok:#34d399;--blue:#7c6cff;
  --lucky:'Segoe UI Variable Text','Segoe UI',system-ui,-apple-system,Roboto,'Helvetica Neue',Arial,sans-serif}
html[data-theme=pro] body,html[data-theme=pro] body:not(#x){font-family:var(--lucky);color:var(--text);letter-spacing:0;
  background:radial-gradient(1100px 620px at 0% 0%,rgba(139,92,246,.13),transparent 60%),radial-gradient(1000px 640px at 100% 100%,rgba(59,130,246,.10),transparent 60%),#0b0e14}
html[data-theme=pro] .em{display:none!important}
html[data-theme=pro] .sbt{display:inline}
html[data-theme=pro] button{font-family:var(--lucky);letter-spacing:0;text-shadow:none}
html[data-theme=pro] button:focus-visible{outline:2px solid var(--b1);outline-offset:1px}
html[data-theme=pro] input{background:#10141d;border:1px solid var(--line2);border-radius:9px;color:var(--text)}
html[data-theme=pro] input:focus{outline:2px solid var(--b1)}
/* raised panels */
html[data-theme=pro] .card,html[data-theme=pro] aside,html.custom[data-theme=pro] [data-block]{background:linear-gradient(180deg,#161c29,#121722);
  border:1px solid var(--line);border-radius:14px;box-shadow:inset 0 1px 0 rgba(255,255,255,.04),0 10px 28px -14px rgba(0,0,0,.7)}
html[data-theme=pro] .card{border-top:1px solid var(--line)}
html.custom[data-theme=pro] .tabs{background:transparent;border:0;box-shadow:none}
/* the header: logo tile, app name, and what it is */
html[data-theme=pro] header{position:relative;padding-left:46px;min-height:38px;display:flex;flex-direction:column;justify-content:center;text-align:left}
html[data-theme=pro] h1{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:var(--text);filter:none;text-shadow:none;
  font:700 15px/1.1 var(--lucky);letter-spacing:.09em;white-space:nowrap}
html[data-theme=pro] h1 br{display:none}
html[data-theme=pro] h1::before{content:'FC';position:absolute;left:0;top:50%;transform:translateY(-50%);width:36px;height:36px;border-radius:10px;
  background:var(--brand);display:grid;place-items:center;font:800 13px/1 var(--lucky);letter-spacing:.02em;color:#fff;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.3),0 6px 16px -6px rgba(139,92,246,.8)}
html[data-theme=pro] h1::after{content:'Stream control panel';display:block;margin-top:3px;font:500 11.5px/1 var(--lucky);color:var(--muted);letter-spacing:0}
/* top bar */
html[data-theme=pro] .bar button.fs,html[data-theme=pro] .tabs>button{background:linear-gradient(180deg,#1e2534,#191f2c);border:1px solid var(--line2);
  border-radius:9px;color:var(--text);font:600 13px/1 var(--lucky);padding:8px 12px;box-shadow:inset 0 1px 0 rgba(255,255,255,.05)}
html[data-theme=pro] .bar button.fs:active,html[data-theme=pro] .tabs>button:active{background:var(--btnh)}
html[data-theme=pro] .tabs>button.on{background:var(--brand);border-color:transparent;color:#fff}
html[data-theme=pro] .fst{display:inline!important}
html[data-theme=pro] button.off{background:linear-gradient(180deg,#fb5b73,#e11d48);border:1px solid rgba(255,255,255,.12);border-radius:9px;color:#fff;
  font:650 13px/1 var(--lucky);padding:9px 14px;letter-spacing:0;box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 6px 16px -8px rgba(244,63,94,.9)}
html[data-theme=pro] button.off:active{background:#be123c}
html[data-theme=pro] button.off.sure,html[data-theme=pro] button.sure{background:linear-gradient(180deg,#fcd34d,#f59e0b)!important;border-color:transparent!important;color:#1c1203!important}
html[data-theme=pro] .dot{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:99px;color:var(--muted);font:600 11.5px/1 var(--lucky);padding:5px 9px}
html[data-theme=pro] .dot::before{width:7px;height:7px}
html[data-theme=pro] .dot.ok{color:#cfd6e4}
html[data-theme=pro] .dot.ok::before{box-shadow:0 0 0 3px rgba(52,211,153,.18)}
html[data-theme=pro] .dot.bad{color:#fff;border-color:rgba(244,63,94,.6);background:rgba(244,63,94,.12)}
html[data-theme=pro] .cbadge,html[data-theme=pro] .tn{background:var(--brand);font-family:var(--lucky)}
html[data-theme=pro] .cbadge.gold{background:var(--gold);color:#1c1203}
html[data-theme=pro] button.compalert{background:linear-gradient(180deg,#fb5b73,#e11d48)!important;border-color:transparent!important}
html[data-theme=pro] #status{background:linear-gradient(180deg,#161c29,#121722);border:1px solid var(--line);border-radius:12px;font:500 13px/1.35 var(--lucky);color:var(--text)}
html[data-theme=pro] #status b{color:var(--ok);font-weight:650}
html[data-theme=pro] #toast{background:#1a2130;border:1px solid rgba(139,92,246,.5);border-radius:10px;font:600 13px var(--lucky);box-shadow:0 10px 30px -10px #000}
/* panel titles: an icon chip, then the name */
html[data-theme=pro] h2,html[data-theme=pro] .ch h2,html[data-theme=pro] aside h3{display:flex;align-items:center;gap:9px;padding:0;background:none;color:var(--text);
  text-shadow:none;font:650 14px/1.2 var(--lucky);letter-spacing:0;text-transform:none}
html[data-theme=pro] .ch h2::before,html[data-theme=pro] aside h3::before{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;
  background:color-mix(in srgb,var(--c,var(--b1)) 20%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c,var(--b1)) 35%,transparent);
  font:400 14px/1 'Segoe UI Emoji','Noto Color Emoji',sans-serif}
html[data-theme=pro] .lights .ch h2::before{content:'\\1F4A1'}
html[data-theme=pro] .likes .ch h2::before{content:'\\2764\\FE0F'}
html[data-theme=pro] .chat .ch h2::before{content:'\\1F4AC'}
html[data-theme=pro] aside h3{--c:#f59e0b}
html[data-theme=pro] aside h3::before{content:'\\1F47B'}
html[data-theme=pro] aside .n{background:rgba(255,255,255,.06);border:1px solid var(--line2);color:var(--text);font:650 12px/1.3 var(--lucky)}
html[data-theme=pro] aside .hint,html[data-theme=pro] .tog,html[data-theme=pro] .lgoal,html[data-theme=pro] .ch .to,html[data-theme=pro] .empty{
  color:var(--muted);font-family:var(--lucky);font-weight:500}
html[data-theme=pro] .tog input{accent-color:var(--b1)}
html[data-theme=pro] aside button.off{background:rgba(244,63,94,.08);color:#fda4af;border-color:rgba(244,63,94,.45);box-shadow:none}
html[data-theme=pro] .who{background:#171d2a;border:1px solid var(--line);border-radius:10px}
html[data-theme=pro] .pips i{background:var(--b1)}
html[data-theme=pro] .who small{color:var(--muted)}
/* effects: a tinted panel per group, tiles with an icon chip in the group's colour */
html[data-theme=pro] .grp{background:color-mix(in srgb,var(--c) 5%,rgba(255,255,255,.01))!important;border:1px solid color-mix(in srgb,var(--c) 15%,transparent)!important;
  border-radius:12px!important;padding:7px!important}
html.custom[data-theme=pro] .groups{padding:8px}
html[data-theme=pro] .grp h3{color:color-mix(in srgb,var(--c) 60%,#fff);font:700 11.5px/1 var(--lucky);letter-spacing:.08em;text-transform:uppercase;padding:2px 2px 3px}
html[data-theme=pro] .grp h3::before{content:'';width:7px;height:7px;border-radius:50%;background:var(--c);flex:none;box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 22%,transparent)}
html[data-theme=pro] .grp h3 span{margin-left:auto;padding:2px 7px;border-radius:99px;background:color-mix(in srgb,var(--c) 14%,transparent);
  color:color-mix(in srgb,var(--c) 70%,#fff);font:650 10.5px/1.2 var(--lucky);letter-spacing:0}
html[data-theme=pro] .groups button{background:linear-gradient(180deg,color-mix(in srgb,var(--c) 10%,#1b2231),#171d2a);
  border:1px solid color-mix(in srgb,var(--c) 20%,transparent);border-radius:10px;box-shadow:inset 0 1px 0 rgba(255,255,255,.04);color:var(--text)}
html[data-theme=pro] .groups button:active{background:color-mix(in srgb,var(--c) 22%,#1b2231);transform:scale(.98)}
html[data-theme=pro] .gb .ic{background:color-mix(in srgb,var(--c) 22%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 30%,transparent)}
html[data-theme=pro] .groups .tx b{color:var(--text);font-weight:600;letter-spacing:0;text-shadow:none;text-transform:none}
html[data-theme=pro] .groups button small{color:var(--muted);font-weight:500}
/* card buttons */
html[data-theme=pro] .card .row button,html[data-theme=pro] .lside button{background:linear-gradient(180deg,#1e2534,#191f2c);border:1px solid var(--line2);
  border-radius:10px;color:var(--text);font:600 13px/1.15 var(--lucky);letter-spacing:0;box-shadow:inset 0 1px 0 rgba(255,255,255,.05);text-shadow:none}
html[data-theme=pro] .card .row button:active,html[data-theme=pro] .lside button:active{background:var(--btnh);transform:scale(.98)}
html[data-theme=pro] .card .row button.warm{background:linear-gradient(180deg,rgba(251,191,36,.2),rgba(251,191,36,.08));border-color:rgba(251,191,36,.4);color:var(--gold)}
html[data-theme=pro] .card .row button .bi{font-size:20px;margin-bottom:5px}
html[data-theme=pro] .sw button.hit,html[data-theme=pro] .card .row button.hit,html[data-theme=pro] .lside button.hit{outline:2px solid var(--b1);outline-offset:1px}
/* lights: the room */
html[data-theme=pro] .room button.bulb{background:linear-gradient(180deg,#1e2534,#191f2c);border:1px solid var(--line2);border-radius:11px;color:var(--muted);
  font:600 11.5px/1 var(--lucky);box-shadow:none}
html[data-theme=pro] .room .lampo{border-style:solid}
html[data-theme=pro] .room button.pick{border:1px solid var(--b1);color:var(--text);background:linear-gradient(180deg,rgba(139,92,246,.2),rgba(59,130,246,.1));
  box-shadow:0 0 0 3px rgba(139,92,246,.15)}
html[data-theme=pro] .room button.pick::after{background:var(--brand);color:#fff}
html[data-theme=pro] .bulb i{border:1px solid rgba(255,255,255,.14);background:#252c3a}
html[data-theme=pro] .bulb.on i{border-color:rgba(255,255,255,.4);box-shadow:0 0 14px -2px var(--g,transparent)}
/* lights: switches with an icon, the name and a sliding toggle */
html[data-theme=pro] .lside .fxs button.tg{flex-direction:row;justify-content:flex-start;align-items:center;gap:8px;padding:4px 10px}
html[data-theme=pro] .tg .tic{display:block;font-size:16px;flex:none}
html[data-theme=pro] .fxs .tg span{display:block;flex:1;min-width:0;font:600 12.5px/1.15 var(--lucky);text-align:left;color:var(--muted);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
html[data-theme=pro] .tg.on span{color:var(--text)}
html[data-theme=pro] .tg i{position:relative;flex:none;width:30px;height:17px;padding:0;border:0;border-radius:99px;background:#2a3244}
html[data-theme=pro] .tg i::after,html[data-theme=pro] .tg.on i::after{content:'';position:absolute;top:2px;left:2px;width:13px;height:13px;border-radius:50%;
  background:#8e98ad;transition:left .15s}
html[data-theme=pro] .tg.on i{background:var(--brand)}
html[data-theme=pro] .tg.on i::after{left:15px;background:#fff}
html[data-theme=pro] .tg.on,html[data-theme=pro] .lside .tg.on{background:linear-gradient(180deg,#1e2534,#191f2c)!important;border-color:rgba(139,92,246,.4)!important;
  box-shadow:none!important;color:var(--text)!important}
html[data-theme=pro] .sbr{color:var(--muted);font:600 12px/1 var(--lucky)}
html[data-theme=pro] .sbr b{font-size:14px}
html[data-theme=pro] .sbr input{accent-color:var(--b1);background:none;border:0}
html[data-theme=pro] button.strip{font:600 13px/1 var(--lucky)}
html[data-theme=pro] button.strip.ok{color:var(--ok);border-color:rgba(52,211,153,.45);background:linear-gradient(180deg,rgba(52,211,153,.12),rgba(52,211,153,.04))}
html[data-theme=pro] .strip .sd{box-shadow:inset 0 0 0 1px rgba(255,255,255,.35)}
/* colours */
html[data-theme=pro] .sw button{border:2px solid rgba(255,255,255,.1);box-shadow:inset 0 0 0 2px rgba(0,0,0,.18),0 6px 14px -8px var(--s)!important;
  font:650 9.5px/1 var(--lucky);color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)}
html[data-theme=pro] .sw button.rb{background:conic-gradient(#ff5a5f,#ffb020,#f5e04d,#34d399,#3fb3ff,#8b6bff,#ff6bd5,#ff5a5f)}
/* likes */
html[data-theme=pro] .ring{background:conic-gradient(#8b5cf6 0%,#3b82f6 calc(var(--p,0)*1%),#1f2635 0);box-shadow:0 0 30px -12px rgba(139,92,246,.6);padding:6px}
html[data-theme=pro] .ring>div{background:linear-gradient(180deg,#161c29,#121722)}
html[data-theme=pro] .ring b{font:700 clamp(18px,3.6vmin,30px)/1 var(--lucky);color:var(--text)}
html[data-theme=pro] .ring small{font:500 11px var(--lucky);color:var(--muted)}
html[data-theme=pro] .chat .row button{flex-direction:column;justify-content:center}
@media (pointer:coarse),(hover:none){html[data-theme=pro] button:hover{background:inherit}}
@media (pointer:fine){html[data-theme=pro] .card .row button:hover,html[data-theme=pro] .lside button:hover,html[data-theme=pro] .bar button.fs:hover{background:var(--btnh)}
  html[data-theme=pro] .groups button:hover{border-color:color-mix(in srgb,var(--c) 50%,transparent);box-shadow:none}}
/* fitting it into the tablet's boxes: icon beside the name on the effect tiles, small switches without icons */
html[data-theme=pro] .grp,html.custom[data-theme=pro] .grp{padding:5px!important;gap:4px}
html[data-theme=pro] .grp h3,html.custom[data-theme=pro] .grp h3{font:700 11px/1 var(--lucky);letter-spacing:.08em}
html[data-theme=pro] .gb button,html.custom[data-theme=pro] .gb button{flex-direction:row;align-items:center;justify-content:flex-start;gap:7px;padding:4px 7px}
html[data-theme=pro] .gb .ic,html.custom[data-theme=pro] .gb .ic{width:24px;height:24px;border-radius:7px;font-size:13px;flex:none}
html[data-theme=pro] .gb .tx{flex:1;min-width:0}
html[data-theme=pro] .gb .tx b,html.custom[data-theme=pro] .gb .tx b{font-size:12.5px;line-height:1.12}
@container (min-width:85px){html[data-theme=pro] .gb .ic{display:grid}}  /* beside the name, so short tiles keep it too */
@container (max-width:84px){html[data-theme=pro] .gb .ic{display:none!important}}
html[data-theme=pro] .fxs .tg:not(#f-fx) .tic{display:none}
html[data-theme=pro] .fxs .tg:not(#f-fx){gap:4px;padding:4px 6px}
html[data-theme=pro] .fxs .tg:not(#f-fx) i{width:26px;height:15px}
html[data-theme=pro] .fxs .tg:not(#f-fx) i::after{width:11px;height:11px}
html[data-theme=pro] .fxs .tg.on:not(#f-fx) i::after{left:13px}
/* The small light toggles are only 80-92px wide (PC dock, tablet sideways at 1138x711): "Power cut", "Screen" and
   "Bangs" showed as "Powe...", "Scree...". Slimmer padding, and two lines when the toggle is tall enough for them;
   shorter ones (tablet Chrome with its bars) keep the "..." */
html[data-theme=pro] .fxs .tg:not(#f-fx){container-type:size}
@container (min-height:16px){html[data-theme=pro] .fxs .tg:not(#f-fx) span{white-space:normal;line-height:1;font-size:11.5px}}
</style>
<script>try{if(!localStorage.getItem('chaosPro')){localStorage.setItem('chaosPro','1');localStorage.setItem('chaosTheme','pro');}document.documentElement.dataset.theme=localStorage.getItem('chaosTheme')||'pro';}catch(e){document.documentElement.dataset.theme='pro';}</script>
</head><body><div class="app">
<aside data-block="js"><div class="sideh"><h3><span class="em">&#x1F47B; </span>Jumpscares</h3><span class="n" id="jsn" title="Discord jumpscares used today">0</span></div>
<p class="hint" id="jshint">Discord, used today. Everyone gets more at midnight.</p>
<div id="jslist"><div class="empty">No jumpscares yet today</div></div>
<div id="perkbox" hidden><p class="hint"><span class="em">&#x1F3C6; </span>1v1 winners today: free !jumpscare, !chaos and light colours</p><div id="perklist"></div>
<button class="off" onclick="clearPerks(this)">Clear winner perks</button></div>
<label class="tog"><input type="checkbox" id="jsann" onchange="setAnnounce(this.checked)"> Post &ldquo;Jumpscares Reset @everyone&rdquo; in Discord when I reset</label>
<button class="off" id="jsreset" onclick="resetJs()">Reset everyone</button>
</aside><main>
<div class="top" data-block="top">
<header><h1>FORTNITE <br>CHAOS</h1><p class="sub">Test any effect without TikFinity. F8 still works as the panic key.</p></header>
<div class="bar"><label for="secs">Seconds</label><input id="secs" type="number" min="1" placeholder="Seconds">
<button class="off" onclick="go('off')">Turn everything off</button>
<button class="fs" id="holdbtn" onclick="toggleHold()" title="Hold viewer effects: gifts, follows and chat effects wait until you let them go (then play one by one). Your own buttons still work"><span class="em">&#x23F8; </span><span id="holdt">Hold</span></button>
<button class="fs" id="compbtn" onclick="openComp()" title="Stream Companion: chat and regulars, stream health, chat coach"><span class="em">&#x1F4AC; </span>Companion <span class="cbadge" hidden></span></button>
<button class="fs" id="fs" onclick="fullscreen()" title="Hide the browser bars"><span class="em">&#x26F6;</span><span class="fst"> Fullscreen</span></button>
<button class="fs" id="xfs" onclick="exitFullscreen()" title="Show the browser bars again"><span class="em">&#x2715;</span><span class="fst"> Exit fullscreen</span></button>
<button class="fs" id="savelay" onclick="saveLayout(this)" title="Save this layout. Layout reset comes back to it, and a new device or browser starts with it"><span class="em">&#x1F4BE;</span><span class="fst"> Save</span></button>
<button class="fs" id="themebtn" onclick="nextTheme()" title="Change the panel's style: Pro, Neon arcade, Glass, Bold flat"><span class="em">&#x1F3A8;</span><span class="fst"> Style</span></button>
<button class="fs" id="relay" onclick="resetLayout(this)" title="Tap twice: back to the saved layout. Do it again for the starting layout"><span class="em">&#x21BA; </span>Layout</button></div>
<div class="dots"><span class="dot" id="d-bettertok" title="BetterTok live feed (likes, chat, follows)">TikTok</span>
<span class="dot" id="d-discord" title="Discord bot">Discord</span><span class="dot" id="d-lights" title="Tuya lights plugin">Lights</span>
<span class="dot" id="d-hooks" title="Keyboard and mouse hooks (checked while Fortnite is in front)">Hooks</span></div>
LEGEND
</div>
<nav class="tabs" data-block="status"><button data-t="fx" style="--c:#ffb020" onclick="tab('fx')">Effects</button>
<button data-t="lights" style="--c:#ff7ad9" onclick="tab('lights')">Lights</button>
<button data-t="more" style="--c:#3ecf8e" onclick="tab('more')">Likes + chat</button>
<button data-t="js" style="--c:#ffd84d" onclick="tab('js')">Jumpscares <span class="tn" id="tjs">0</span></button>
<button class="compgo" style="--c:#b9a6ff" onclick="openComp()" title="Stream Companion: chat and regulars, stream health, chat coach"><span class="em">&#x1F4AC; </span>Companion <span class="cbadge" hidden></span></button>
<div id="status"><span class="none">Connecting...</span></div></nav>
<div class="groups" data-block="fx">GROUPS</div>
<div class="dock">
<section class="card lights" data-block="lights" style="--c:#ff7ad9"><div class="lmain"><div class="ch"><h2>Lights</h2><span class="to" id="lto"></span></div>
<div class="sw">SWATCHES<button class="rb" onclick="colour('rainbow',this)" title="30s, both bulbs">Rainbow</button></div>
<div class="row lact"><button class="warm" onclick="tap(this,'warm?lamp=0')" title="Bulbs warm white. Ends chat colours and light effects. The Lamp stays as it is">Warm</button>
<button class="lampk" onclick="tap(this,'lamp')" title="Lamp on / off">Lamp</button>
<button onclick="tap(this,'party')" title="Light party (Seconds box, or 20s)"><span class="em">&#x1F389; </span>Party</button><button onclick="tap(this,'powercut')" title="Flicker, then dark for 10s (needs Power cut gift on)">Power cut</button></div></div>
<div class="lside"><div class="now room" id="side" title="Tap Left, Right or Strip to choose where colours go. Tap Lamp to switch it"><button class="bulb" id="b-left" data-s="left" onclick="pickSide(this)"><i></i>Left</button><button class="bulb" id="b-right" data-s="right" onclick="pickSide(this)"><i></i>Right</button>
<button class="bulb" id="b-strip" data-s="strip" onclick="pickSide(this)"><i></i>Strip</button><button class="bulb lampo" id="b-lamp" onclick="tap(this,'lamp')"><i></i>Lamp</button></div>
<div class="fxs"><button class="tg" id="f-fx" onclick="lfx('fx',this)" title="All Chaos light effects on the bulbs"><b class="tic">&#x26A1;</b><span>Effects</span><i></i></button>
<button class="tg" id="f-screen" onclick="lfx('screen',this)" title="Bulbs follow the screen (left half / right half). Off = warm + lamp"><b class="tic">&#x1F5A5;&#xFE0F;</b><span>Screen</span><i></i></button>
<button class="tg" id="f-music" onclick="lfx('music',this)" title="Bulbs dance to the Elgato Music channel. Off = warm + lamp"><b class="tic">&#x1F3B5;</b><span>Music</span><i></i></button>
<button class="tg" id="f-sound" onclick="lfx('sound',this)" title="A white flash on loud bangs in the Elgato Game channel"><b class="tic">&#x1F4A5;</b><span>Bangs</span><i></i></button>
<button class="tg" id="f-powercut" onclick="lfx('powercut',this)" title="Lets the power cut gift turn the lights off"><b class="tic">&#x1F50C;</b><span>Power cut</span><i></i></button></div>
<label class="sbr" title="Screen sync brightness: how bright the bulbs go while they follow the screen"><b>&#x1F5A5;&#xFE0F;&#x2600;&#xFE0F;</b><span class="sbt">Sync</span><input type="range" id="sbr" min="5" max="100" step="5" value="100" oninput="screenBright(this)"><span id="sbrv">100%</span></label>
<button id="strip" class="strip" onclick="stripPick(this)" title="Bluetooth LED strip: this tablet connects to it and copies the Left Light">Strip: connect</button></div></section>
<section class="card likes" data-block="likes" style="--c:#ff3b8d"><div class="ch"><h2>Likes + 1v1</h2></div>
<div class="ring" id="lkring"><div><b id="lk">0</b><small>likes</small></div></div>
<div class="lbar"><i id="lki"></i></div><div class="lgoal" id="lkg">Waiting for likes</div>
<div class="row lk3"><button onclick="tap(this,'likes?count=1000')" title="Add 1,000 test likes">+1,000</button><button onclick="tap(this,'likes')" title="Show the likes card on stream">Show</button>
<button id="lkreset" onclick="resetLikes(this)" title="Back to 0 (tap twice)">Reset</button></div>
<div class="lgoal" id="vsg">1v1: viewers type !1v1 in chat</div>
<div class="row lk3"><button onclick="tap(this,'battle?open=1')" title="Open a 1v1 like battle: the first two to type !1v1 in chat race to 1,000-5,000 likes"><span class="em">&#x2694; </span>Open 1v1</button>
<button onclick="tap(this,'battle?test=1')" title="Two pretend viewers race to 1,000 likes (lights + overlay)">Test 1v1</button>
<button onclick="tap(this,'battle?cancel=1')" title="Stop the 1v1 now, no winner">End 1v1</button></div></section>
<section class="card chat" data-block="chat" style="--c:#3ecf8e"><div class="ch"><h2>Overlay + chat</h2></div>
<div class="row"><button onclick="tap(this,'menu')"><span class="bi">&#x1F381;</span>Gift menu</button><button onclick="tap(this,'lightsmenu')"><span class="bi">&#x1F4A1;</span>Lights menu</button><button onclick="tap(this,'topsender')"><span class="bi">&#x1F3C6;</span>Top senders</button>
<button onclick="tap(this,'vote')"><span class="bi">&#x1F5F3;&#xFE0F;</span>Start chat vote</button><button onclick="tap(this,'chat?user=Test&text=1')"><span class="bi">&#x1F9EA;</span>Test vote 1</button></div></section>
</div>
</main></div><div id="toast"></div><script>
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
let holdStatus=0;  // a message (like the strip's setup hint) stays up this long before the status line takes over again
function setStatus(h){if(Date.now()<holdStatus)return;if(h!==lastStatus){lastStatus=h;document.getElementById('status').innerHTML=h;}}  // only touch the page when it changed
// One check at a time, each scheduled after the last one finishes, so slow answers can't pile up. Paused while the
// tablet's screen is off or the tab is hidden, and slower while Fortnite Chaos isn't answering (up to every 10s),
// so a tablet left on the panel all night isn't hammering the network.
function schedule(ms){clearTimeout(next);if(!document.hidden)next=setTimeout(status,ms);}
// Hold viewer effects: the button turns amber and says how many are waiting
function showHold(h){const b=document.getElementById('holdbtn');if(!b)return;b.classList.toggle('held',!!h.on);
  document.getElementById('holdt').textContent=h.on?('Held'+(h.queued?' ('+h.queued+')':'')+' - resume'):'Hold';}
async function toggleHold(){try{showHold(await (await get('/hold')).json());}catch(e){}}
async function status(){
  if(busy)return;busy=true;
  try{
    const s=await (await get('/status')).json();
    fails=0;
    const parts=Object.entries(s.active).map(([n,l])=>'<b>'+n+'</b> '+l+'s');
    setStatus(parts.length?'Running: '+parts.join(' &middot; '):'<span class="none">Nothing running</span>');
    if(s.jumpscares)showJs(s.jumpscares);
    if(s.perks)showPerks(s.perks);
    if(s.likes)showLikes(s.likes);
    if(s.hold)showHold(s.hold);
    showBattle(s.battle);
    if(s.lightfx)showLightFx(s.lightfx);
    if(s.bulbs)showBulbs(s.bulbs);
    if(s.strip)stripApp(s.strip);
    showDots(s);
  }catch(e){
    fails++;
    ['bettertok','discord','lights','hooks'].forEach(k=>dot(k,''));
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
  document.getElementById('jsn').textContent=document.getElementById('tjs').textContent=j.people.reduce((a,p)=>a+p.used,0);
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
// 1v1 winners and the perks they have left (they use them in TikTok chat)
let perkKey='';
function showPerks(p){
  const key=JSON.stringify(p);if(key===perkKey)return;perkKey=key;
  document.getElementById('perkbox').hidden=!p.length;
  document.getElementById('perklist').innerHTML=p.map(e=>{
    const left=[e.jumpscare?'&#x1F47B;'+e.jumpscare:'',e.chaos?'&#x1F381;'+e.chaos:'',e.colour?'&#x1F4A1;'+e.colour:''].filter(Boolean).join(' ');
    return '<div class="who'+(left?'':' out')+'"><span class="av" data-i="&#x1F3C6;"></span><div class="wt"><b>'+esc(e.name)+
      (e.wins>1?' x'+e.wins:'')+(e.test?' (test)':'')+'</b><span class="pips"><small>'+(left||'all used')+'</small></span></div></div>';}).join('');
}
async function clearPerks(b){  // tap twice: no confirm() pop-ups in the tablet app
  if(!b.dataset.sure){b.dataset.sure=1;b.textContent='Tap again to clear';setTimeout(()=>{delete b.dataset.sure;b.textContent='Clear winner perks';},3000);return;}
  delete b.dataset.sure;b.textContent='Clear winner perks';hit(b);
  try{await get('/battle?clearperks=1');}catch(e){}perkKey='';}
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
// Status dots, the likes card, light colours
const DOT={connected:'ok',ok:'ok',connecting:'wait',reconnecting:'wait',waiting:'wait',error:'bad',down:'bad'};
function dot(k,c){const e=document.getElementById('d-'+k);if(e&&e.className!=='dot '+c)e.className='dot '+c;}
function showDots(s){
  dot('bettertok',DOT[s.bettertok]||'');dot('discord',DOT[s.discord]||'');dot('lights',DOT[s.lights]||'');
  const h=s.hooks||{};  // the keyboard is only checked while Fortnite is in front (the mouse hook is only on when needed)
  dot('hooks',!h.game_in_front?'':h.keyboard_checked===null?'wait':h.keyboard_checked<30?'ok':'bad');
}
const fmt=n=>Number(n).toLocaleString('en');
function showLikes(L){
  document.getElementById('lk').textContent=fmt(L.total);
  const goal=L.every?(Math.floor(L.total/L.every)+1)*L.every:0;
  const pct=L.every?L.total%L.every/L.every*100:0;document.getElementById('lki').style.width=pct+'%';
  document.getElementById('lkring').style.setProperty('--p',pct.toFixed(1));
  document.getElementById('lkg').textContent=!L.every?'Light party off (like_party_every is 0)':
    fmt(goal-L.total)+' more to '+fmt(goal)+' = light party';
}
function showBattle(B){
  const sd=B&&B.sides,t=!B?'1v1: viewers type !1v1 in chat':B.state==='join'?'1v1 open: '+sd.map(d=>d.cls==='wait'?'(waiting)':d.name).join(' vs ')+' - to '+fmt(B.goal):
    sd.map(d=>d.name+' '+d.cnt.split(' /')[0]).join(' vs ')+(B.state==='done'?' - '+(sd.find(d=>d.cls==='win')||{name:'draw'}).name+(sd.some(d=>d.cls==='win')?' wins':''):' - to '+fmt(B.goal));
  const el=document.getElementById('vsg');if(el.textContent!==t)el.textContent=t;
}
function hit(b){if(!b)return;b.classList.add('hit');setTimeout(()=>b.classList.remove('hit'),350);}
function tap(b,name){hit(b);go(name);}
// Which lights a colour goes to: any mix of Left, Right and Strip (saved on this tablet). Strip without the bulb it
// copies gives the strip a colour of its own; Strip with that bulb keeps it copying the bulb, effects and all.
let picked={left:1,right:1,strip:0};
try{const p=JSON.parse(localStorage.getItem('chaosPick'));if(p)picked=p;}catch(e){}
function showPick(){const n=[];Array.prototype.forEach.call(document.querySelectorAll('#side [data-s]'),
  x=>{const k=x.getAttribute('data-s');x.classList.toggle('pick',!!picked[k]);if(picked[k])n.push(x.textContent);});
  const t=document.getElementById('lto');if(t)t.textContent=n.length?'to '+n.join(' + '):'tap a light to choose';}
function pickSide(b){const k=b.getAttribute('data-s');picked[k]=picked[k]?0:1;
  try{localStorage.setItem('chaosPick',JSON.stringify(picked));}catch(e){}showPick();}
showPick();
function colour(c,b){
  if(!picked.left&&!picked.right&&!picked.strip){alertOnce('Pick Left, Right or Strip first');return;}
  hit(b);let q='colour?c='+c;
  if(picked.left&&!picked.right)q+='&side=left';else if(picked.right&&!picked.left)q+='&side=right';
  else if(!picked.left)q+='&bulbs=0';
  if(picked.strip)q+='&strip=1';
  go(q);
}
// Light switches (saved in the lights plugin, same as the Stream Deck keys) and the live view of every light
function tg(k,on,dim){const b=document.getElementById('f-'+k);if(!b)return;b.classList.toggle('on',!!on);b.classList.toggle('dim',!!dim);}
let sbrAt=0,sbrT=null;
function screenBright(el){ // the slider: shows the % at once, sends it after a short pause in dragging
  document.getElementById('sbrv').textContent=el.value+'%';sbrAt=Date.now();clearTimeout(sbrT);
  sbrT=setTimeout(async()=>{try{const r=await (await get('/screenbright?pct='+el.value)).json();if(!r.ok)alertOnce(r.error||'Lights did not answer');}catch(e){}},150);
}
function showLightFx(f){tg('fx',f.enabled);['screen','music','sound','powercut'].forEach(k=>tg(k,f[k],!f.enabled));
  const sb=document.getElementById('sbr');if(sb&&f.bright&&Date.now()-sbrAt>3000&&document.activeElement!==sb){sb.value=f.bright;document.getElementById('sbrv').textContent=f.bright+'%';}
  const m=document.querySelector('#f-music i');if(m){if(f.music&&f.bpm)m.dataset.bpm=f.bpm+' bpm';else delete m.dataset.bpm;}}
async function lfx(k,b){
  hit(b);const on=!b.classList.contains('on');b.classList.toggle('on',on);
  try{const r=await (await get('/lightfx?name='+k+'&on='+(on?1:0))).json();if(!r.ok)alertOnce(r.error||'Lights did not answer');}catch(e){}
  status();
}
function bulbShow(id,on,rgb,gone,tip){
  const e=document.getElementById(id);if(!e)return;
  const col=on?(rgb?'rgb('+rgb.join(',')+')':'#ffd27a'):'#2b2440';
  const i=e.firstChild;if(i.style.background!==col){i.style.background=col;e.style.setProperty('--g',col);}
  e.classList.toggle('on',!!on);e.classList.toggle('gone',!!gone);if(tip)e.title=tip;
}
function showBulbs(list){
  list.forEach(l=>{const n=String(l.name||'').toLowerCase();
    const id=l.lamp?'b-lamp':n.indexOf('left')>=0?'b-left':n.indexOf('right')>=0?'b-right':'';
    if(l.lamp){const lb=document.getElementById('lampbtn');if(lb)lb.classList.toggle('on',!!l.on);}
    if(id)bulbShow(id,l.on,l.rgb,!l.connected,l.name+(l.connected?(l.on?' (on)':' (off)'):' (not connected)'));});
}
let likeSure=0;
function resetLikes(b){
  if(!b.classList.contains('sure')){b.classList.add('sure');b.textContent='Tap again';
    clearTimeout(likeSure);likeSure=setTimeout(()=>{b.classList.remove('sure');b.textContent='Reset';},4000);return;}
  clearTimeout(likeSure);b.classList.remove('sure');b.textContent='Reset';go('likes?reset=1');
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
// Tabs (short and narrow screens only; big screens show everything at once and ignore this)
function tab(t){
  document.body.setAttribute('data-tab',t);try{localStorage.setItem('chaosTab',t)}catch(e){}
  Array.prototype.forEach.call(document.querySelectorAll('.tabs [data-t]'),b=>b.classList.toggle('on',b.getAttribute('data-t')===t));
}
tab((function(){try{return localStorage.getItem('chaosTab')}catch(e){}})()||'fx');
// Bluetooth LED strip (Lotus Lantern app, shows up as BLEDOM / ELK-BLEDOM). The PC's Bluetooth can't reach it, so
// this page connects to it with Web Bluetooth and copies the colour Chaos gives at /strip/state (one of the bulbs).
// Chrome only allows Bluetooth on https or localhost pages, so on the tablet the panel's address must be added
// to chrome://flags "Insecure origins treated as secure". The strip takes one connection: close Lotus Lantern.
const STRIP_SVC=0xfff0,STRIP_CHR=0xfff3,STRIP_NAMES=['BLEDOM','ELK','MELK'];
const STRIP_EVERY=200,STRIP_RESEND=3000;  // ask Chaos 5x a second; send the whole state again every 3s anyway, so
                                          // the strip comes back into step if its own remote or a glitch changed it
const strip={dev:null,chr:null,connecting:false,paused:false,busy:false,sent:'',sentAt:0,on:null,fails:0,rgb:null,ok:true};
let stripRetry=0,stripTimer=0;
// The button says what the strip is doing, and its dot shows the colour on the strip right now.
function stripShow(t,c,tip){
  const b=document.getElementById('strip');
  const dot=strip.chr&&!strip.paused&&strip.rgb?'<i class="sd" style="background:rgb('+strip.rgb.join(',')+')"></i>':'';
  const h=dot+esc(t),cls='strip '+(c||'');
  if(b.innerHTML!==h)b.innerHTML=h;if(b.className!==cls)b.className=cls;if(tip&&b.title!==tip)b.title=tip;
}
function stripChip(){if(appLink){bulbShow('b-strip',!!appLink.rgb,appLink.rgb,false);return;}bulbShow('b-strip',!!(strip.chr&&!strip.paused&&strip.on!==false&&strip.rgb),strip.rgb,!strip.chr);}
function stripLabel(){  // the steady label once connected
  if(strip.paused)stripShow('Strip: paused','wait','Tap to turn the strip back on');
  else if(!strip.ok)stripShow('Strip: no colour','bad','Connected, but Chaos has no bulb colour to copy (lights plugin down?)');
  else stripShow(strip.on===false?'Strip: off':'Strip: on','ok',(strip.dev&&strip.dev.name||'Strip')+' copies the bulb. Tap to pause (turns it off)');
}
// The Strip Link app on this tablet can drive the strip in the background instead of this page. While it runs,
// this page lets go of the strip (it takes only one connection), shows what the app is doing, and the button
// pauses/resumes the app through Chaos.
let appLink=null;
const APP_WORDS={on:['Strip: on','ok'],off:['Strip: off','ok'],paused:['Strip: paused','wait'],
  connecting:['Strip: connecting','wait'],nocolour:['Strip: no colour','bad'],nostrip:['Strip: not found','bad']};
function stripApp(st){
  appLink=st.link?st:null;
  if(!appLink)return;
  if(strip.dev){const d=strip.dev;strip.dev=null;strip.chr=null;clearTimeout(stripRetry);try{d.gatt.disconnect()}catch(e){}stripWake();}
  strip.rgb=appLink.rgb||null;
  const w=APP_WORDS[appLink.link]||['Strip: '+appLink.link,'wait'];
  stripShow(w[0]+' (app)',w[1],appLink.link==='paused'?'Strip Link app: tap to turn the strip back on':'Strip Link app drives the strip. Tap to pause (turns it off)');
  stripChip();
}
function stripWhyNot(){
  if(!window.isSecureContext)return 'Bluetooth blocked: chrome://flags, "Insecure origins treated as secure", add '+location.origin;
  if(!navigator.bluetooth)return 'This browser has no Web Bluetooth (use Chrome on the tablet).';
  return '';
}
// Tap: not set up -> says how; connected -> pause / resume; otherwise -> pick the strip (Chrome's own chooser)
async function stripPick(b){
  hit(b);
  if(appLink){try{stripApp(Object.assign({},appLink,await (await get('/strip/pause')).json()));}catch(e){}return;}
  const why=stripWhyNot();if(why){stripShow('Strip: needs setup','bad',why);alertOnce(why);return;}
  if(strip.chr){strip.paused=!strip.paused;strip.sent='';stripLabel();return;}
  try{
    stripUse(await navigator.bluetooth.requestDevice({filters:STRIP_NAMES.map(n=>({namePrefix:n})),optionalServices:[STRIP_SVC]}));
  }catch(e){if(!strip.chr&&!strip.connecting)stripShow(strip.dev?'Strip: not found':'Strip: connect',strip.dev?'bad':'',
    e.name==='NotFoundError'?'No strip picked':e.message);}
}
function alertOnce(t){document.getElementById('status').textContent=t;lastStatus='';holdStatus=Date.now()+20000;}
function stripUse(d){
  if(strip.dev!==d){
    if(strip.dev)try{strip.dev.gatt.disconnect()}catch(e){}
    strip.dev=d;strip.chr=null;
    d.addEventListener('gattserverdisconnected',()=>{if(strip.dev===d)stripLost('Lost the strip');});
  }
  stripWake();stripConnect();
}
function stripLost(why){
  strip.chr=null;stripShow('Strip: reconnecting','wait',why+', trying again');stripSoon(1500);
}
function stripSoon(ms){clearTimeout(stripRetry);stripRetry=setTimeout(stripConnect,ms);}
async function stripConnect(){
  const d=strip.dev;if(!d||strip.chr||strip.connecting||appLink)return;  // one attempt at a time; the app has it
  strip.connecting=true;clearTimeout(stripRetry);
  stripShow('Strip: connecting','wait','Connecting to '+(d.name||'the strip'));
  try{
    let late;
    const c=await Promise.race([
      d.gatt.connect().then(g=>g.getPrimaryService(STRIP_SVC)).then(v=>v.getCharacteristic(STRIP_CHR)),
      new Promise((_,no)=>{late=setTimeout(()=>no(new Error('timed out')),12000);})]).finally(()=>clearTimeout(late));
    if(strip.dev===d){
      strip.chr=c;strip.sent='';strip.on=null;strip.fails=0;
      await stripWrite('7e00016400000000ef');  // brightness 100%: the colour itself carries the bulb's brightness
      stripLabel();
    }
  }catch(e){
    if(strip.dev===d){strip.chr=null;try{d.gatt.disconnect()}catch(x){}  // also stops a hung attempt
      stripShow('Strip: not found','bad','Strip not reachable ('+e.message+'). Is Lotus Lantern closed? Retrying.');stripSoon(4000);}
  }finally{strip.connecting=false;}
}
function stripWrite(h){
  const c=strip.chr,v=new Uint8Array(h.match(/../g).map(x=>parseInt(x,16)));
  return c.writeValueWithoutResponse?c.writeValueWithoutResponse(v):c.writeValue(v);
}
const hx=n=>('0'+Math.max(0,Math.min(255,n|0)).toString(16)).slice(-2);
// Ask Chaos what the bulb shows, send the strip only what changed (plus a full resend every 3s). One at a time,
// never piling up. Three failed writes in a row = the link is dead even if Chrome never said so: reconnect.
async function stripTick(){
  if(strip.chr&&!strip.busy){
    strip.busy=true;
    try{
      let on=false,rgb=[0,0,0];
      if(!strip.paused){
        const s=await (await get('/strip/state')).json();
        strip.ok=!!s.ok;
        if(s.ok){on=s.on;rgb=s.rgb;strip.rgb=s.on?s.rgb:[0,0,0];}
        if(strip.paused){on=false;rgb=[0,0,0];}  // paused while we waited for Chaos: don't flash the colour first
      }
      if(strip.paused||strip.ok){
        const key=on+':'+rgb.join(','),stale=Date.now()-strip.sentAt>STRIP_RESEND;
        if(strip.chr&&(key!==strip.sent||stale)){
          try{
            if(on!==strip.on||stale)await stripWrite(on?'7e0004f00001ff00ef':'7e0004000000ff00ef');
            if(on)await stripWrite('7e000503'+rgb.map(hx).join('')+'00ef');
            strip.on=on;strip.sent=key;strip.sentAt=Date.now();strip.fails=0;
          }catch(e){if(++strip.fails>=3){try{strip.dev.gatt.disconnect()}catch(x){}stripLost('The strip stopped answering');}}
        }
      }
      if(strip.chr)stripLabel();
    }catch(e){}  // Chaos not answering: keep the strip as it is and ask again
    stripChip();
    strip.busy=false;
  }
  if(!strip.chr)stripChip();
  clearTimeout(stripTimer);stripTimer=setTimeout(stripTick,STRIP_EVERY);
}
// Keep the tablet's screen on while the strip is connected: with the screen off Chrome freezes this page and the
// strip stops following the bulbs. Chrome drops the lock whenever the page is hidden, so take it again on return.
let wake=null;
async function stripWake(){
  const want=!!strip.dev&&!document.hidden;
  if(want&&!wake&&navigator.wakeLock){try{wake=await navigator.wakeLock.request('screen');
    wake.addEventListener('release',()=>{wake=null;});}catch(e){}}
  else if(!want&&wake){try{wake.release()}catch(e){}wake=null;}
}
document.addEventListener('visibilitychange',()=>{stripWake();if(!document.hidden&&strip.dev&&!strip.chr)stripConnect();});
// Reconnect by itself after a reload when Chrome remembers the strip (not every Chrome version can; else tap Strip)
(async()=>{
  if(stripWhyNot()){stripShow('Strip: needs setup','bad',stripWhyNot());return;}
  try{
    const ds=navigator.bluetooth.getDevices?await navigator.bluetooth.getDevices():[];
    const d=ds.find(x=>STRIP_NAMES.some(n=>(x.name||'').toUpperCase().startsWith(n)));
    await new Promise(r=>setTimeout(r,2500));  // give /status a moment to say whether the Strip Link app has it
    if(d&&!appLink)stripUse(d);
  }catch(e){}
})();
stripTick();
// ---- Rearranging the panel (saved on this device) ----
// Hold a button for half a second, then drag: it moves among its neighbours. Hold any other part of a box, then
// drag: the whole box moves. Pinch a box with two fingers: spread sideways = wider, up/down = taller, and it
// follows the middle of your fingers. Ctrl + mouse wheel resizes a box on a PC. "Layout" puts everything back.
// A quick tap still works as normal; only a hold starts a move, and the tap that ends a move never fires.
const LAYOUT_OFF=matchMedia('(max-height:620px),(max-width:900px)');  // the tab layout: no rearranging there
const BOXES=['.groups','.sw','.lact','.fxs','.likes .row','.chat .row'];  // button groups whose buttons can be reordered
const NAMES={js:'Jumpscares',top:'Top bar',status:'Status',fx:'Effects',lights:'Lights',likes:'Likes',chat:'Overlay + chat'};
function loadJ(k){try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}}
let lay=loadJ('chaosLayout')||{},order=loadJ('chaosOrder')||{},zTop=1;
function saveLay(){try{localStorage.setItem('chaosLayout',JSON.stringify(lay));localStorage.setItem('chaosOrder',JSON.stringify(order));}catch(e){}}
const bkey=b=>b.id||b.getAttribute('onclick')||b.textContent.trim();
const blocks=()=>Array.prototype.slice.call(document.querySelectorAll('[data-block]'));
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),r1=v=>Math.round(v*10)/10;
function boxOf(b){for(const s of BOXES){const c=b.closest(s);if(c)return {sel:s,el:c};}return null;}
function toast(t){const e=document.getElementById('toast');e.textContent=t||'';e.classList.toggle('on',!!t);}
// Panel style: saved on this device, and passed to the tablet's screen page (when the panel is inside it) so its
// Lights page matches. The screen page sends the style back when the panel loads.
const THEMES=[['pro','Pro'],['neon','Neon arcade'],['glass','Glass'],['flat','Bold flat']];
function setTheme(t,tell){
  if(!THEMES.some(x=>x[0]===t))t='pro';
  document.documentElement.dataset.theme=t;try{localStorage.setItem('chaosTheme',t);}catch(e){}
  if(tell&&window.parent!==window){try{window.parent.postMessage({chaosTheme:t},'*');}catch(e){}}
}
let themeToast=null;
function nextTheme(){
  const i=THEMES.findIndex(x=>x[0]===document.documentElement.dataset.theme),n=THEMES[(i+1)%THEMES.length];
  setTheme(n[0],true);toast('Style: '+n[1]);clearTimeout(themeToast);themeToast=setTimeout(()=>toast(''),1500);
}
window.addEventListener('message',e=>{if(e.data&&typeof e.data.chaosTheme==='string')setTheme(e.data.chaosTheme,false);});
// each effect button keeps its group colour wherever it's moved to
Array.prototype.forEach.call(document.querySelectorAll('.groups button'),b=>b.style.setProperty('--c',getComputedStyle(b).getPropertyValue('--c').trim()));
// put buttons back in the saved order
for(const sel in order){
  const box=document.querySelector(sel);if(!box)continue;
  const btns=Array.prototype.slice.call(box.querySelectorAll('button'));if(!btns.length)continue;
  const by={};btns.forEach(b=>by[bkey(b)]=b);
  const home=btns[0].parentNode,done=new Set();
  // each button goes to the end of its own group in turn, so the effects keep their columns (one home for the rest)
  order[sel].forEach(k=>{const b=by[k];if(b&&!done.has(b)){(sel==='.groups'?b.parentNode:home).appendChild(b);done.add(b);}});
  btns.forEach(b=>{if(!done.has(b))home.appendChild(b);});
}
function placeOne(el){
  const p=lay.blocks&&lay.blocks[el.getAttribute('data-block')];
  if(p&&document.documentElement.classList.contains('custom')){
    el.style.left=p.x+'%';el.style.top=p.y+'%';el.style.width=p.w+'%';el.style.height=p.h+'%';el.style.zIndex=p.z||1;
    zTop=Math.max(zTop,p.z||1);
  }else{el.style.left=el.style.top=el.style.width=el.style.height=el.style.zIndex='';}
}
function applyLayout(){
  document.documentElement.classList.toggle('custom',!LAYOUT_OFF.matches&&!!lay.blocks&&Object.keys(lay.blocks).length>0);
  blocks().forEach(placeOne);
}
LAYOUT_OFF.onchange=applyLayout;
// The first move takes a snapshot of where every box is now, so nothing jumps when the page switches to free layout.
function freeze(){
  if(document.documentElement.classList.contains('custom'))return;
  const W=innerWidth,H=innerHeight;lay.blocks={};
  blocks().forEach(el=>{const r=el.getBoundingClientRect();if(!r.width||!r.height)return;
    lay.blocks[el.getAttribute('data-block')]={x:r1(r.left/W*100),y:r1(r.top/H*100),w:r1(r.width/W*100),h:r1(r.height/H*100),z:1};});
  applyLayout();
}
function toTop(id){lay.blocks[id].z=++zTop;}
// Snapping and resizing (in % of the screen). Let go of a moved box and it lines up with the nearest box edge (or
// the screen edge) if it's within SNAP. Resizing a box (pinch) moves the boxes that share an edge with it, live: make
// Lights wider and Likes next to it gets narrower, make it narrower and Likes grows to fill the space. Neighbours
// never shrink below MINW x MINH, and a box can't grow over a box it isn't touching. GAP = thin line between boxes.
const GAP=0.7,EDGE=0.4,SNAP=3,TOUCH=2.5,MINW=8,MINH=6;
function edges(b){return {l:b.x,t:b.y,r:b.x+b.w,b:b.y+b.h};}
function wall(id,me,dir,skip){  // the nearest edge in that direction among boxes beside this one, else the screen edge
  let best=dir==='r'||dir==='b'?100-EDGE:EDGE;
  for(const k in lay.blocks){
    if(k===id||(skip&&skip.indexOf(k)>=0))continue;const o=edges(lay.blocks[k]);
    if(dir==='l'||dir==='r'){
      if(Math.min(me.b,o.b)-Math.max(me.t,o.t)<1)continue;  // not beside it
      if(dir==='r'&&o.l>me.l+1)best=Math.min(best,o.l-GAP);
      if(dir==='l'&&o.r<me.r-1)best=Math.max(best,o.r+GAP);
    }else{
      if(Math.min(me.r,o.r)-Math.max(me.l,o.l)<1)continue;
      if(dir==='b'&&o.t>me.t+1)best=Math.min(best,o.t-GAP);
      if(dir==='t'&&o.b<me.b-1)best=Math.max(best,o.b+GAP);
    }
  }
  return best;
}
// Which boxes touch each edge of this one (a gap of up to TOUCH counts), to move with it while it's resized
function linksOf(id){
  const me=edges(lay.blocks[id]),L={l:[],r:[],t:[],b:[]};
  for(const k in lay.blocks){
    if(k===id)continue;const o=edges(lay.blocks[k]);
    const side=Math.min(me.b,o.b)-Math.max(me.t,o.t)>=1,above=Math.min(me.r,o.r)-Math.max(me.l,o.l)>=1;
    if(side&&Math.abs(o.l-me.r)<=TOUCH)L.r.push(k);
    if(side&&Math.abs(me.l-o.r)<=TOUCH)L.l.push(k);
    if(above&&Math.abs(o.t-me.b)<=TOUCH)L.b.push(k);
    if(above&&Math.abs(me.t-o.b)<=TOUCH)L.t.push(k);
  }
  return L;
}
function snapAnim(el){el.classList.add('snapping');clearTimeout(el._snap);el._snap=setTimeout(()=>el.classList.remove('snapping'),200);}
function snapMove(id){
  const b=lay.blocks[id],me=edges(b);
  const pick=(a,c)=>{const best=Math.abs(a)<=Math.abs(c)?a:c;return Math.abs(best)<=SNAP?best:0;};
  b.x=r1(clamp(b.x+pick(wall(id,me,'l')-me.l,wall(id,me,'r')-me.r),0,100-b.w));
  b.y=r1(clamp(b.y+pick(wall(id,me,'t')-me.t,wall(id,me,'b')-me.b),0,100-b.h));
}
// Resize box `id` to the edges n (from its size when the pinch started, P), moving its linked neighbours with it
function resizeTo(P,n){
  const L=P.links,S=P.snap;
  for(const k of L.r)n.r=Math.min(n.r,S[k].x+S[k].w-MINW-GAP);  // each neighbour keeps its minimum size
  for(const k of L.l)n.l=Math.max(n.l,S[k].x+MINW+GAP);
  for(const k of L.b)n.b=Math.min(n.b,S[k].y+S[k].h-MINH-GAP);
  for(const k of L.t)n.t=Math.max(n.t,S[k].y+MINH+GAP);
  for(const d of ['l','r','t','b'])if(P.walls[d]!==null){  // boxes it isn't touching stop it
    n[d]=d==='l'||d==='t'?Math.max(n[d],P.walls[d]):Math.min(n[d],P.walls[d]);}
  if(n.r-n.l<MINW){const c=(n.l+n.r)/2;n.l=c-MINW/2;n.r=c+MINW/2;}
  if(n.b-n.t<MINH){const c=(n.t+n.b)/2;n.t=c-MINH/2;n.b=c+MINH/2;}
  const b=lay.blocks[P.id];Object.assign(b,{x:r1(n.l),y:r1(n.t),w:r1(n.r-n.l),h:r1(n.b-n.t)});
  const moved=new Set();
  // a neighbour that grows into freed space stops at the boxes around it (P.lim), so it never covers another box
  const M=P.lim;
  for(const k of L.r){const nb=lay.blocks[k],e=S[k].x+S[k].w;nb.x=r1(Math.max(b.x+b.w+GAP,M[k+'r']));nb.w=r1(e-nb.x);moved.add(k);}
  for(const k of L.l){const nb=lay.blocks[k];nb.x=S[k].x;nb.w=r1(Math.min(b.x-GAP,M[k+'l'])-S[k].x);moved.add(k);}
  for(const k of L.b){const nb=lay.blocks[k],e=S[k].y+S[k].h;nb.y=r1(Math.max(b.y+b.h+GAP,M[k+'b']));nb.h=r1(e-nb.y);moved.add(k);}
  for(const k of L.t){const nb=lay.blocks[k];nb.y=S[k].y;nb.h=r1(Math.min(b.y-GAP,M[k+'t'])-S[k].y);moved.add(k);}
  placeOne(P.blk);
  moved.forEach(k=>{const el=document.querySelector('[data-block="'+k+'"]');if(el)placeOne(el);});
}
// How far each linked neighbour may grow towards the box being resized: up to the nearest other box beside it
// (or where it is now, if it already overlaps one). Keys like "likesl" = Likes' left edge.
function limitsOf(id,links){
  const M={};
  for(const k of links.r){const me=edges(lay.blocks[k]);M[k+'r']=Math.min(me.l,wall(k,me,'l',[id]));}
  for(const k of links.l){const me=edges(lay.blocks[k]);M[k+'l']=Math.max(me.r,wall(k,me,'r',[id]));}
  for(const k of links.b){const me=edges(lay.blocks[k]);M[k+'b']=Math.min(me.t,wall(k,me,'t',[id]));}
  for(const k of links.t){const me=edges(lay.blocks[k]);M[k+'t']=Math.max(me.b,wall(k,me,'b',[id]));}
  return M;
}
// Let go of a pinch: a free edge (no neighbour moving with it) snaps to a nearby edge only if it's very close
function snapFree(P){
  const b=lay.blocks[P.id],me=edges(b),n=Object.assign({},me);
  for(const d of ['l','r','t','b']){
    if(P.links[d].length)continue;
    const w=wall(P.id,me,d);if(Math.abs(w-me[d])<2)n[d]=w;
  }
  if(n.r-n.l>=MINW){b.x=r1(n.l);b.w=r1(n.r-n.l);}
  if(n.b-n.t>=MINH){b.y=r1(n.t);b.h=r1(n.b-n.t);}
}
const pts=new Map();let press=null,pinch=null,swallowUntil=0;
document.addEventListener('click',e=>{if(Date.now()<swallowUntil){e.preventDefault();e.stopPropagation();}},true);
document.addEventListener('contextmenu',e=>{if(press||pinch)e.preventDefault();},true);  // no long-press menu mid-move
document.addEventListener('pointerdown',e=>{
  if(LAYOUT_OFF.matches||e.button>0)return;
  const blk=e.target.closest('[data-block]');if(!blk||e.target.closest('input,label'))return;
  pts.set(e.pointerId,{x:e.clientX,y:e.clientY,blk:blk});
  if(pts.size===2){startPinch();return;}
  if(pts.size>2)return;
  const btn=e.target.closest('button'),box=btn&&boxOf(btn);
  cancelPress();
  press={id:e.pointerId,x0:e.clientX,y0:e.clientY,blk:blk,btn:box?btn:null,box:box,active:false};
  press.timer=setTimeout(startPress,450);
},true);
function startPress(){
  if(!press)return;
  press.active=true;swallowUntil=Infinity;if(navigator.vibrate)navigator.vibrate(25);
  if(press.btn){press.btn.classList.add('dragging');toast('Moving '+press.btn.textContent.trim().slice(0,24)+': drag it, then let go');}
  else{freeze();const id=press.blk.getAttribute('data-block');if(!lay.blocks[id])return cancelPress();
    press.p0=Object.assign({},lay.blocks[id]);toTop(id);placeOne(press.blk);press.blk.classList.add('moving');
    toast('Moving '+(NAMES[id]||id)+': drag it, then let go. Pinch to resize');}
}
function cancelPress(){if(press){clearTimeout(press.timer);if(press.btn)press.btn.classList.remove('dragging');
  press.blk.classList.remove('moving');}press=null;}
function endPress(){
  if(press.btn){const els=Array.prototype.slice.call(press.box.el.querySelectorAll('button'));order[press.box.sel]=els.map(bkey);}
  else{const id=press.blk.getAttribute('data-block');if(lay.blocks[id]){snapMove(id);snapAnim(press.blk);placeOne(press.blk);}}
  cancelPress();saveLay();toast('');swallowUntil=Date.now()+400;
}
document.addEventListener('pointermove',e=>{
  const p=pts.get(e.pointerId);if(!p)return;p.x=e.clientX;p.y=e.clientY;
  if(pinch){e.preventDefault();movePinch();return;}
  if(!press||press.id!==e.pointerId)return;
  if(!press.active){if(Math.hypot(e.clientX-press.x0,e.clientY-press.y0)>12)cancelPress();return;}  // a swipe, not a hold
  e.preventDefault();
  if(press.btn){  // swap places with whichever neighbour the finger is over
    const tb=(document.elementsFromPoint(e.clientX,e.clientY).map(x=>x.closest('button')).filter(x=>x&&x!==press.btn)[0])||null;
    if(tb&&tb!==press.btn&&press.box.el.contains(tb)){
      const all=Array.prototype.slice.call(press.box.el.querySelectorAll('button'));
      if(all.indexOf(tb)>all.indexOf(press.btn))tb.after(press.btn);else tb.before(press.btn);
    }
  }else{
    const id=press.blk.getAttribute('data-block'),b=lay.blocks[id];
    b.x=r1(clamp(press.p0.x+(e.clientX-press.x0)/innerWidth*100,0,100-b.w));
    b.y=r1(clamp(press.p0.y+(e.clientY-press.y0)/innerHeight*100,0,100-b.h));
    placeOne(press.blk);
  }
},{capture:true,passive:false});
function fingers(){const v=Array.from(pts.values());return [v[0],v[1]];}
function startPinch(){
  cancelPress();freeze();
  const [a,b]=fingers(),blk=a.blk,id=blk.getAttribute('data-block');if(!lay.blocks[id])return;
  pinch={blk:blk,id:id,b0:Object.assign({},lay.blocks[id]),mx:(a.x+b.x)/2,my:(a.y+b.y)/2,
    dx0:Math.abs(a.x-b.x),dy0:Math.abs(a.y-b.y),d0:Math.max(1,Math.hypot(a.x-b.x,a.y-b.y))};
  pinch.links=linksOf(id);pinch.lim=limitsOf(id,pinch.links);pinch.snap={};pinch.walls={};
  for(const k in lay.blocks)pinch.snap[k]=Object.assign({},lay.blocks[k]);
  const me=edges(pinch.b0);
  for(const d of ['l','r','t','b']){  // a box it isn't touching is a wall, unless it already overlaps it
    const w=wall(id,me,d,pinch.links[d]);pinch.walls[d]=(d==='l'||d==='t')?(w<=me[d]+0.1?w:null):(w>=me[d]-0.1?w:null);}
  toTop(id);placeOne(blk);blk.classList.add('moving');swallowUntil=Infinity;toast('Resizing '+(NAMES[id]||id));
}
function movePinch(){
  const [a,b]=fingers();if(!a||!b)return;
  const P=pinch,b0=P.b0,dx=Math.abs(a.x-b.x),dy=Math.abs(a.y-b.y),d=Math.hypot(a.x-b.x,a.y-b.y);
  let sx=P.dx0>60?dx/P.dx0:1,sy=P.dy0>60?dy/P.dy0:1;
  if(P.dx0<=60&&P.dy0<=60)sx=sy=d/P.d0;  // fingers started close together: grow both ways
  const w=clamp(b0.w*sx,MINW,100),h=clamp(b0.h*sy,MINH,100);
  const cx=b0.x+b0.w/2+((a.x+b.x)/2-P.mx)/innerWidth*100,cy=b0.y+b0.h/2+((a.y+b.y)/2-P.my)/innerHeight*100;
  const x=clamp(cx-w/2,0,100-w),y=clamp(cy-h/2,0,100-h);
  resizeTo(P,{l:x,r:x+w,t:y,b:y+h});
}
function fingerUp(e){
  if(!pts.has(e.pointerId))return;pts.delete(e.pointerId);
  if(pinch){if(pts.size<2){const P=pinch;P.blk.classList.remove('moving');snapFree(P);snapAnim(P.blk);placeOne(P.blk);
    pinch=null;saveLay();toast('');swallowUntil=Date.now()+400;}return;}
  if(press&&press.id===e.pointerId){if(press.active)endPress();else cancelPress();}
}
document.addEventListener('pointerup',fingerUp,true);
document.addEventListener('pointercancel',fingerUp,true);
document.addEventListener('wheel',e=>{  // PC: Ctrl + wheel over a box resizes it
  if(!e.ctrlKey||LAYOUT_OFF.matches)return;const blk=e.target.closest('[data-block]');if(!blk)return;
  e.preventDefault();freeze();const id=blk.getAttribute('data-block'),b=lay.blocks[id];if(!b)return;
  const P={id:id,blk:blk,links:linksOf(id),snap:{},walls:{}};P.lim=limitsOf(id,P.links);
  for(const k2 in lay.blocks)P.snap[k2]=Object.assign({},lay.blocks[k2]);
  const me=edges(b);
  for(const d of ['l','r','t','b']){const w2=wall(id,me,d,P.links[d]);P.walls[d]=(d==='l'||d==='t')?(w2<=me[d]+0.1?w2:null):(w2>=me[d]-0.1?w2:null);}
  const k=e.deltaY<0?1.05:1/1.05,w=b.w*k,h=b.h*k,x=b.x+(b.w-w)/2,y=b.y+(b.h-h)/2;
  resizeTo(P,{l:x,r:x+w,t:y,b:y+h});saveLay();
},{passive:false});
// Save: the layout goes to Fortnite Chaos (panel-layout.json), so it's kept even if the browser forgets it, and the
// other devices' panels can start from it. Layout reset goes back to it; reset again for the starting layout.
let laySure=0,savedLay=null;
const layJSON=()=>JSON.stringify({lay:lay,order:order});
async function saveLayout(b){
  hit(b);const c=new AbortController(),t=setTimeout(()=>c.abort(),3000);
  try{const r=await (await fetch('/panel/layout',{method:'POST',body:layJSON(),cache:'no-store',signal:c.signal})).json();
    if(!r.ok)throw 0;savedLay=JSON.parse(layJSON());b.classList.add('done');setTimeout(()=>b.classList.remove('done'),1500);
    alertOnce('Layout saved');
  }catch(e){alertOnce('Could not save the layout: Fortnite Chaos did not answer');}finally{clearTimeout(t);}
}
function resetLayout(b){
  if(!b.classList.contains('sure')){b.classList.add('sure');b.textContent='Tap again';
    clearTimeout(laySure);laySure=setTimeout(()=>{b.classList.remove('sure');b.innerHTML='&#x21BA; Layout';},4000);return;}
  const toSaved=savedLay&&savedLay.lay&&savedLay.lay.blocks&&JSON.stringify(savedLay)!==layJSON();
  lay=toSaved?savedLay.lay:{};order=toSaved?(savedLay.order||{}):{};saveLay();location.reload();
}
// The saved layout: kept for Layout reset, and used straight away by a browser that has no layout of its own yet
get('/panel/layout').then(r=>r.json()).then(j=>{
  if(!j||!j.lay||!j.lay.blocks)return;savedLay=j;if(!LAYOUT_OFF.matches)document.documentElement.classList.add('hassaved');
  let none=false;try{none=localStorage.getItem('chaosLayout')===null;}catch(e){}  // never had one (a reset keeps {})
  if(none&&!LAYOUT_OFF.matches){lay=j.lay;order=j.order||{};saveLay();location.reload();}
}).catch(()=>{});
applyLayout();
if(!(document.documentElement.requestFullscreen||document.documentElement.webkitRequestFullscreen)||/ChaosScreen/.test(navigator.userAgent))
  document.getElementById('fs').style.display='none';  // the tablet's Chaos Screen app is already full screen
// Stream Companion (stream_companion.py) opens over the panel in a frame, so switching is instant and the panel keeps
// running underneath (lights, the strip, fullscreen). It keeps watching while it's hidden: its beeps play here (this
// is the page that's been tapped, so it's allowed sound), and the Companion button shows how many people are waiting
// for a hello, and goes red when the stream has a problem. Its own Chaos button, Esc, or Back comes back here.
const compBtns=Array.prototype.slice.call(document.querySelectorAll('#compbtn,.compgo'));
let compFrame=null,compAc=null;
function compMsg(m){if(compFrame&&compFrame.contentWindow)compFrame.contentWindow.postMessage(m,location.origin);}
function compOpen(){return document.documentElement.classList.contains('comp');}
function compMake(){
  compFrame=document.createElement('iframe');compFrame.id='compframe';compFrame.title='Stream Companion';
  compFrame.allow='autoplay';compFrame.src='/companion/?embed=1';
  compFrame.onload=()=>compMsg({cs:'shown',on:compOpen()});
  document.body.appendChild(compFrame);
}
// The tablet's Chaos Screen app: tell it when Stream Companion is open, so its Back button closes it (the app
// passes Back down as a {cs:'back'} message) instead of reloading the whole screen.
function compApp(on){try{if(window.ChaosScreen&&ChaosScreen.companion)ChaosScreen.companion(!!on);}catch(e){}}
addEventListener('pagehide',()=>compApp(false));
function openComp(push){
  if(!compFrame)compMake();
  document.documentElement.classList.add('comp');compMsg({cs:'shown',on:true});compUnlock();compApp(true);
  try{localStorage.setItem('chaosComp','1')}catch(e){}
  if(push!==false&&!(history.state&&history.state.comp))history.pushState({comp:1},'');
}
function closeComp(fromBack){
  document.documentElement.classList.remove('comp');compMsg({cs:'shown',on:false});compApp(false);
  try{localStorage.setItem('chaosComp','0')}catch(e){}
  if(!fromBack&&history.state&&history.state.comp)history.back();
  status();
}
addEventListener('popstate',()=>{if(compOpen())closeComp(true);});
function compUnlock(){
  if(!compAc){try{compAc=new (window.AudioContext||window.webkitAudioContext)()}catch(e){}}
  if(compAc&&compAc.state==='suspended')compAc.resume();
}
document.addEventListener('pointerdown',()=>{if(compFrame)compUnlock();},{passive:true});
function compTone(f,t0,d,type,vol){
  if(!compAc)return;const o=compAc.createOscillator(),g=compAc.createGain(),n=compAc.currentTime;o.type=type||'sine';o.frequency.value=f;
  g.gain.setValueAtTime(vol||.22,n+t0);g.gain.exponentialRampToValueAtTime(.001,n+t0+d);o.connect(g).connect(compAc.destination);o.start(n+t0);o.stop(n+t0+d+.05);
}
const COMP_SFX={hello(){compTone(880,0,.15);compTone(1320,.12,.25)},fav(){compTone(784,0,.14);compTone(988,.12,.14);compTone(1319,.24,.3)},
  alarm(){for(let i=0;i<3;i++){compTone(520,i*.32,.22,'square',.18);compTone(390,i*.32+.14,.16,'square',.18)}},
  nudge(){compTone(660,0,.2,'triangle');compTone(660,.28,.2,'triangle')},gift(){compTone(1047,0,.12);compTone(1319,.09,.12);compTone(1568,.18,.22)}};
addEventListener('message',e=>{
  if(e.data&&e.data.cs==='back'&&(e.source===window.parent||e.source===window)){if(compOpen())closeComp(true);return;}  // Chaos Screen's Back
  if(e.origin!==location.origin||!compFrame||e.source!==compFrame.contentWindow||!e.data)return;
  const d=e.data;
  if(d.cs==='close')closeComp();
  else if(d.cs==='sound'){compUnlock();if(compAc&&COMP_SFX[d.n])COMP_SFX[d.n]();}
  else if(d.cs==='badge')compBtns.forEach(b=>{
    const s=b.querySelector('.cbadge');if(s){s.hidden=!d.waiting;s.textContent=d.waiting;s.classList.toggle('gold',!!d.thank);}
    const bad=!!d.alert||d.level==='bad';b.classList.toggle('compalert',bad);
    b.title='Stream Companion'+(d.waiting?': '+d.waiting+' to say hi to'+(d.thank?' ('+d.thank+' to thank)':''):'')+
      (bad?' - the stream has a problem':'')+(d.coach?' - the coach has an idea':'');
  });
});
if(compBtns.length&&compBtns[0].style.display!=='none'){  // loaded in the background, so it can watch from the start
  compMake();
  let was=null;try{was=localStorage.getItem('chaosComp')}catch(e){}
  if(was==='1')openComp(false);  // it was open when this page was last closed or reloaded
}
status();
</script></body></html>'''.replace("GROUPS", "".join(
    "<section class='grp' style='--c:%s;--n3:%d;--n4:%d'><h3>%s<span>%d</span></h3><div class='gb'>%s</div></section>" % (
        PANEL_COLORS.get(title, "#9b6bff"), -(-len(names) // 3), -(-len(names) // 4), title, len(names), "".join(
            "<button onclick=\"go('%s')\"><span class='ic'>%s</span><span class='tx'><b>%s</b><small>%s <code>/%s</code></small></span></button>"
            % (n, MENU_INFO.get(n, ("", ""))[0], _menu_name(n), MENU_INFO.get(n, ("", ""))[1], n.split("?")[0])
            for n in names)) for title, names in _panel_columns())).replace("LEGEND", "<div class='legend'>%s</div>" % "".join(
    "<span><i style='background:%s'></i>%s</span>" % (c, t) for t, c in
    (("Controls", PANEL_COLORS["Controls"]), ("Aim", PANEL_COLORS["Aim + map"]), ("Screen", PANEL_COLORS["Screen"]),
     ("Specials", PANEL_COLORS["Specials"])))).replace("SWATCHES", "".join(
    "<button style='--s:hsl(%d,%d%%,%d%%)' onclick=\"colour('%s',this)\" title='%s'></button>" % (
        LIGHT_COLOURS[c][0], LIGHT_COLOURS[c][1] // 10, 92 if not LIGHT_COLOURS[c][1] else 58, c, c.title())
    for c in PANEL_SWATCHES))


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


def _viewer_handle(body):
    """The viewer's @handle in a webhook body (BetterTok's live-feed shape or an action webhook), or None."""
    parsed = _parse(body)
    return (_find(parsed, "viewer_username") or (None if _creator_handle(parsed) else _find(parsed, "username"))
            or _find(parsed, "uniqueid"))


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
                "likes", "lightsmenu", "powercut", "command/jumpscare", "lightfx", "screenbright", "warm", "lamp", "battle", "hold"]  # routes that don't fire an effect
ROUTES = sorted(RANDOM_POOL) + ["random", "wheel", "chaos"] + OTHER_ROUTES
ACTIVATE_ROUTES = set(ROUTES) - set(OTHER_ROUTES)
# Routes with Discord names in them, or that can post @everyone in Discord. Only the panel (same address),
# scripts and tools that aren't a web page get these: other websites open in your browser can't call or read
# them, and no CORS headers go out on them. The effect routes stay open to web pages, as TikFinity needs.
PRIVATE_ROUTES = {"hold", "status", "jumpscares", "jumpscares/reset", "jumpscares/announce", "hooks/test", "panel/layout"}
PANEL_LAYOUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "panel-layout.json")  # the panel's Save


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

    def handle_error(self, request, client_address):
        # A browser source, overlay or tablet that hangs up mid-request (reloading, closing, Wi-Fi blip) isn't
        # a problem, so no scary traceback for it. Anything else still gets printed.
        if isinstance(sys.exc_info()[1], ConnectionError):
            return
        super().handle_error(request, client_address)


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

    def _companion(self, u):
        """Stream Companion's page and its data, at /companion (see stream_companion.py). Viewer names and notes,
        so no other website may read it (no CORS) or change it."""
        self.private = True
        if companion is None:
            return self._reply(404, {"error": f"Stream Companion didn't load: {_companion_error}"})
        if self.command == "POST" and not self._same_site():
            log_stamped(f"blocked {u.path} from another website ({self.headers.get('Origin') or 'unknown'})")
            return self._reply(403, {"error": "only the companion page can use this"})
        if u.path == "/companion":  # so the page's own links (api/...) and /companion/api agree
            self.send_response(301)
            self.send_header("Location", "/companion/" + ("?" + u.query if u.query else ""))
            self.send_header("Content-Length", "0")
            return self.end_headers()
        code, body, ctype = companion.handle(self.command, u.path[len("/companion"):], u.query,
                                             getattr(self, "body", b"") if self.command == "POST" else b"")
        return self._send(code, body, ctype)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/companion" or u.path.startswith("/companion/"):
            return self._companion(u)
        name = u.path.strip("/").lower()
        self.private = name in PRIVATE_ROUTES
        if self.private and not self._same_site():
            log_stamped(f"blocked /{name} from another website "
                f"({self.headers.get('Origin') or self.headers.get('Host') or 'unknown'})")
            return self._reply(403, {"error": "only the test panel can use this"})
        if name in ("overlay", "overlay.html"):  # LIVE Studio only accepts links that end like a file/domain
            return self._send(200, OVERLAY_HTML.encode(), "text/html")
        if name in ("panel", "panel.html"):
            page = PANEL_HTML if companion is not None else PANEL_HTML.replace(  # no stream_companion.py: no button
                'class="fs" id="compbtn"', 'class="fs" id="compbtn" style="display:none"').replace(
                'class="compgo"', 'class="compgo" style="display:none"')
            return self._send(200, page.encode(), "text/html")
        if name == "overlay/state":
            return self._reply(200, overlay_state())
        if name == "strip/state":  # the colour the tablet should put on the Bluetooth strip
            q = parse_qs(u.query)
            link = (q.get("link") or [""])[0][:40]
            state = dict(strip_state(), paused=_strip_paused["on"])
            if link:  # the Strip Link app: remember what it's doing, for the panel's Strip button
                _strip_link.update(at=time.time(), state=link,
                                   rgb=None if _strip_paused["on"] or not state.get("on") else state.get("rgb"))
            return self._reply(200, state)
        if name == "strip/pause":  # the panel's Strip button while the app drives the strip: ?on=1/0, else toggles
            v = (parse_qs(u.query).get("on") or [""])[0]
            _strip_paused["on"] = (v == "1") if v in ("0", "1") else not _strip_paused["on"]
            return self._reply(200, strip_link_status())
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
        if secs is not None and not (math.isfinite(secs) and secs > 0):
            secs = None  # nan / inf / 0 / negative: use the normal length (nan or inf would never end)
        elif secs is not None:
            secs = min(secs, MAX_LINK_SECONDS)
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
        elif name == "powercut":  # the power cut light gift (TikFinity / BetterTok action, or the panel)
            went = power_cut(_clean(who), "link")
            self._reply(200, {"ok": True, "powercut": went, "on": light_features["powercut"], "lights": bool(LIGHTS_URL)})
        elif name == "screenbright":  # the panel's screen sync brightness slider: ?pct=5-100
            try:
                pct = max(5, min(100, int(float((q.get("pct") or ["0"])[0]))))
            except (ValueError, OverflowError):  # ?pct=inf would otherwise crash the request
                pct = 0
            if not pct or not LIGHTS_URL:
                self._reply(400, {"ok": False, "error": "pct must be 5-100, or lights are off"})
            else:
                try:
                    r = json.loads(_direct.open(f"{LIGHTS_URL}/fx/screenbright?pct={pct}", timeout=1.5).read())
                    screen_bright["pct"] = int(r.get("pct") or pct)
                    self._reply(200, {"ok": True, "pct": screen_bright["pct"]})
                except Exception:
                    self._reply(200, {"ok": False, "error": "lights plugin not answering"})
        elif name == "lightfx":  # the panel's light switches: ?name=fx|screen|sound|powercut&on=1/0 (else toggles)
            which = (q.get("name") or [""])[0].strip().lower()
            on = (q.get("on") or [""])[0]
            if which not in ("fx",) + tuple(light_features) or not LIGHTS_URL:
                self._reply(400, {"ok": False, "error": "unknown light switch, or lights are off"})
            else:
                cur = lights_fx_on["on"] if which == "fx" else light_features[which]
                want = on == "1" if on in ("0", "1") else not cur
                path = f"enable?on={int(want)}" if which == "fx" else f"feature?name={which}&on={int(want)}"
                try:
                    _direct.open(
                        f"{LIGHTS_URL}/fx/{path}", timeout=1.5).read()
                    if which == "fx":
                        lights_fx_on["on"] = want
                    else:
                        light_features[which] = want
                    log_stamped(f"lights: {which} {'on' if want else 'off'} (panel)")
                    self._reply(200, {"ok": True, "name": which, "on": want})
                except Exception:
                    self._reply(200, {"ok": False, "error": "lights plugin not answering"})
        elif name in ("warm", "lamp") and not LIGHTS_URL:
            self._reply(200, {"ok": False, "error": "lights are off (no lights_url in config.json)"})
        elif name == "warm":  # the panel's Warm button: bulbs warm white, Lamp on, light effects and colours end
            try:
                lamp = "?lamp=0" if (q.get("lamp") or [""])[0] == "0" else ""  # ?lamp=0: bulbs only (the Warm button)
                _direct.open(f"{LIGHTS_URL}/fx/warm{lamp}", timeout=1.5).read()
                strip_own()  # the strip copies its bulb again, so it goes warm too
                self._reply(200, {"ok": True})
            except Exception:
                self._reply(200, {"ok": False, "error": "lights plugin not answering"})
        elif name == "hold":  # the panel's Hold button: ?on=1 / ?on=0, else toggles
            on = (q.get("on") or [""])[0]
            self._reply(200, dict(ok=True, **set_hold(on == "1" if on in ("0", "1") else not _hold["on"])))
        elif name == "lamp":  # the panel's Lamp button: ?on=1 / ?on=0, else toggles. Leaves the bulbs alone
            on = (q.get("on") or [""])[0]
            try:
                r = json.loads(_direct.open(
                    f"{LIGHTS_URL}/fx/lamp" + (f"?on={on}" if on in ("0", "1") else ""), timeout=1.5).read())
                if r.get("ok"):
                    log_stamped(f"lights: lamp {'on' if r.get('on') else 'off'} (panel)")
                self._reply(200, r)
            except Exception:
                self._reply(200, {"ok": False, "error": "lights plugin not answering"})
        elif name == "lightsmenu":  # the superfan lights menu on the overlay; ?show=1 / ?show=0, else toggles
            show = (q.get("show") or [""])[0]
            with lock:
                lights_menu["on"] = show == "1" if show in ("0", "1") else not lights_menu["on"]
                on = lights_menu["on"]
            self._reply(200, {"ok": True, "lightsmenu": on})
        elif name == "chat":
            user = (q.get("user") or q.get("nickname") or [""])[0]
            text = (q.get("text") or q.get("comment") or q.get("message") or [""])[0]
            if body and not text and (parsed := _parse(body)) is not None:
                text = _first(parsed, ("comment", "message", "text", "content")) or ""
                user = user or b_who or ""
            vid = (q.get("id") or [""])[0] or ("test:" + _clean(user).lower() if user else "")
            command = tiktok_command(text, {"viewer_id": vid, "viewer_username": vid.removeprefix("test:"),
                                            "display_name": user})
            self._reply(200, {"ok": True, "voted": add_chat(_clean(user), text), "command": command})
        elif name == "vote":
            self._reply(200, {"ok": True, "options": start_vote()})
        elif name == "party":  # smart-light party only (e.g. a BetterTok action for a new superfan); ?seconds= sets length
            length = secs if secs and secs > 0 else PARTY_SECONDS
            lights("start", name="party", seconds=round(min(length, 120), 2))
            log_stamped(f"light party for {_clean(who) or 'someone'} ({length:g}s)")
            self._reply(200, {"ok": True, "party": length, "lights": bool(LIGHTS_URL)})
        elif name == "battle":  # 1v1 like battle: ?open=1 (&goal=), ?test=1, ?cancel=1, ?join=Name, ?like=left|right&count=
            def arg(k):
                return (q.get(k) or [""])[0]

            out = {"ok": True}
            # clearing perks and the test fighters are the panel's: another website can't do them (open / cancel /
            # test stay open to anything, e.g. a Stream Deck or TikFinity action)
            if any(arg(k) for k in ("clearperks", "perk", "join", "like")) and not self._same_site():
                log_stamped(f"blocked /battle from another website ({self.headers.get('Origin') or 'unknown'})")
                return self._reply(403, {"error": "only the test panel can use this"})
            if arg("clearperks"):
                perk_clear()
                log_stamped("panel cleared today's 1v1 winner perks")
            elif arg("perk"):  # ?perk=jumpscare|colour|chaos&who=Name: a test viewer uses one (no superfan check)
                who_id = [f"test:{arg('who').lower()}"]
                if arg("perk") == "chaos":
                    out["result"] = tiktok_chaos_perk(who_id, arg("who"))
                elif arg("perk") == "jumpscare":
                    out["result"] = tiktok_jumpscare(who_id, arg("who"), "test", {}, who_id)
                elif arg("perk") == "colour":
                    out["result"] = tiktok_light_colour(("", arg("c") or "purple"), who_id, arg("who"), {}, who_id)
            elif arg("cancel"):
                out["ended"] = battle_cancel("panel")
            elif arg("test"):
                threading.Thread(target=_battle_test, args=(_int(arg("goal")),), daemon=True).start()
            elif arg("open"):
                out["opened"] = battle_open(arg("goal") or None)
            elif arg("join"):
                out["join"] = battle_join([f"test:{arg('join').lower()}"], arg("join"), test=True, pic=arg("pic") or None)
            elif arg("like"):
                i = 0 if arg("like").lower().startswith("l") else 1
                f = battle["fighters"]
                if i < len(f):
                    battle_like(list(f[i]["ids"])[:1], arg("count") or 100)
            out["battle"] = battle_card(time.time())
            out["perks"] = perk_list()
            self._reply(200, out)
        elif name == "likes":  # /likes shows the likes card; ?count=1000 adds test likes, ?total= sets the total,
            count, total = (q.get("count") or [""])[0], (q.get("total") or [""])[0]  # ?reset=1 starts again at 0
            if (q.get("reset") or [""])[0]:
                reset_likes("reset link")
            elif count or total:
                add_likes(count, total if total else None, "test", "test")
            like_show["until"] = max(like_show["until"], time.time() + LIKE_SHOW_SECONDS)
            self._reply(200, {"ok": True, "likes": likes["total"], "parties": likes["parties"],
                              "party_every": _like_every()})
        elif name == "colour":  # test a chat light colour without going live: /colour?c=rainbow (no superfan check)
            c = (q.get("c") or q.get("colour") or [""])[0].strip().lower()   # the panel adds &strip=1 to colour the
            side = (q.get("side") or [""])[0].strip().lower()                # strip too, &bulbs=0 for the strip only
            bulbs = (q.get("bulbs") or [""])[0] != "0"
            to_strip = (q.get("strip") or [""])[0] == "1"
            if c not in LIGHT_COLOURS or side not in ("",) + LIGHT_SIDES or not (bulbs or to_strip):
                self._reply(400, {"ok": False, "error": "unknown colour or side", "colours": list(LIGHT_COLOURS),
                                  "sides": list(LIGHT_SIDES)})
            else:
                secs_on = _set_light_colour(c, "test link", side) if bulbs else (
                    LIGHT_RAINBOW_SECONDS if c == "rainbow" else LIGHT_COLOUR_SECONDS)
                if to_strip:
                    if bulbs and (not side or STRIP_FOLLOWS.startswith(side)):
                        strip_own()  # the bulb it copies gets this colour, so the strip just copies it (effects too)
                    elif c == "rainbow":
                        strip_own(rainbow=True)
                    else:
                        h, sat = LIGHT_COLOURS[c]
                        strip_own([round(v * 255) for v in colorsys.hsv_to_rgb(h / 360, sat / 1000, 1)])
                    if not bulbs:
                        log_stamped(f"panel turned the strip {c}")
                self._reply(200, {"ok": True, "colour": c, "side": side or "both", "bulbs": bulbs, "strip": to_strip,
                                  "seconds": secs_on, "lights": bool(LIGHTS_URL)})
        elif name == "command/jumpscare":  # a BetterTok command action: counts like "!jumpscare" in Discord
            names = _viewer_names(body, who) if body else [who]
            handles = _viewer_handles(body) if body else [(q.get(k) or [""])[0] for k in ("username", "uniqueid")]
            # the @handle first, as in TikTok chat, so the same viewer's command from both only counts once
            ids = [_viewer_handle(body)] + [n for n in names if n != who] + [who] if body else handles + [who]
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
            status["likes"] = {"total": likes["total"], "every": _like_every()}
            status["hold"] = hold_state()
            status["battle"] = battle_card(time.time())
            status["perks"] = perk_list()
            status["lights"] = lights_state()
            status["lightfx"] = {"enabled": lights_fx_on["on"], **light_features, "bpm": _music_now["bpm"],
                                 "bright": screen_bright["pct"]}
            status["bulbs"] = light_bulbs
            status["strip"] = strip_link_status()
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
        elif name == "panel/layout":  # the panel's saved layout: GET it, or POST {"lay":..,"order":..} to save it
            if self.command == "POST":
                try:
                    saved = json.loads(getattr(self, "body", b"") or b"{}")
                    assert isinstance(saved.get("lay"), dict) and isinstance(saved.get("order"), dict)
                    data = json.dumps(saved, separators=(",", ":"))
                    assert len(data) < 200_000
                except Exception:
                    return self._reply(400, {"ok": False, "error": "not a layout"})
                tmp = f"{PANEL_LAYOUT_FILE}.{threading.get_ident()}.tmp"
                try:
                    with open(tmp, "w", encoding="utf-8") as f:
                        f.write(data)
                    os.replace(tmp, PANEL_LAYOUT_FILE)
                except OSError as e:
                    return self._reply(200, {"ok": False, "error": f"couldn't save the layout ({e.strerror or e})"})
                log_stamped("panel layout saved")
                self._reply(200, {"ok": True})
            else:
                try:
                    with open(PANEL_LAYOUT_FILE, encoding="utf-8") as f:
                        self._reply(200, json.load(f))
                except Exception:
                    self._reply(200, {})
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
                log_stamped(f"webhook /{name} for {gift} from {who or 'someone'} ignored:"
                    " gifts come from the BetterTok live feed (turn that BetterTok action off)")
                return self._reply(200, {"ok": True, "effect": None, "skipped": "gifts come from the live feed"})
            if body and not gift and _looks_like_follow(body) and follow_is_repeat(_viewer_names(body, who),
                                                                                   _is_test_viewer(body)):
                log_stamped(f"follow from {who or 'someone'} (webhook /{name}) already fired today, skipped")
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
    # Ahead of normal threads: the keyboard swaps and the look up / look down / inverted mouse corrections must
    # land within a millisecond of your real input, or the camera visibly jumps away and snaps back while the
    # PC is maxed out (Fortnite + LIVE Studio). Also keeps Windows from dropping the hooks for being slow.
    _high_priority_thread()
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
                log_error()
        return user32.CallNextHookEx(None, nCode, wParam, lParam)

    def mproc(nCode, wParam, lParam):
        # mouse moves skip straight through, except the watchdog's test nudge (1px and back, no app sees it)
        if nCode == 0 and wParam == WM_MOUSEMOVE:
            try:
                if MSLLHOOKSTRUCT.from_address(lParam).dwExtraInfo == PROBE:
                    hook_seen["mouse"] = time.time()
                    return 1
            except Exception:
                log_error()
        elif nCode == 0 and wParam in (WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONDOWN, WM_RBUTTONUP, WM_MOUSEWHEEL):
            try:
                m = MSLLHOOKSTRUCT.from_address(lParam)
                if handle_mouse(wParam, m.flags, m.dwExtraInfo):
                    return 1
            except Exception:
                log_error()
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
        log_stamped(f"WARNING: Windows removed the {which} hook (it answered too slowly) - "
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
                log_error()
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
            log_error()
        root.after(16 if screens.keys() & {"dvd", "jumpscare"} else 30 if screens.keys() & {"flashbang", "blink", "creeper"} else 50, poll)

    poll()
    root.mainloop()


# ---------------- Stream Companion ----------------
# The panel's Companion button opens it: chat and regulars, stream health, and the dead-chat coach, at /companion.
# It lives in stream_companion.py; Fortnite Chaos just runs it. If that file is missing, everything else still works.
try:
    import stream_companion as companion
    _companion_error = ""
except Exception as e:
    companion, _companion_error = None, repr(e)


def start_companion():
    if companion is None:
        log(f"  note: Stream Companion didn't load ({_companion_error}) - the panel's Companion button won't work")
        return
    try:
        companion.extra_tags = lambda v: perk_tags([v.get("id"), v.get("handle")])  # "1V1 WINNER" on their card
        companion.start(f"http://127.0.0.1:{PORT}")
    except Exception:
        log("WARNING: Stream Companion couldn't start:")
        log_error()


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
    threading.Thread(target=_battle_loop, daemon=True, name="1v1").start()
    threading.Thread(target=_lights_worker, daemon=True).start()
    if LIGHTS_URL:
        for target in (_light_features_poll, _screen_sync_loop, _sound_flash_loop, _music_sync_loop):
            threading.Thread(target=target, daemon=True).start()
    threading.Thread(target=vote_loop, daemon=True).start()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    threading.Thread(target=start_companion, daemon=True, name="companion-start").start()  # reads its files first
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
        if companion is not None:
            companion.stop()  # saves the regulars book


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
