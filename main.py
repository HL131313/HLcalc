# -*- coding: utf-8 -*-
from __future__ import division
import json
import math
import os
import sys
import time
import pygame

APP_NAME = "HL Calc"
WIDTH = 640
HEIGHT = 480
FPS = 15
MAX_DIGITOS = 15

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "hlcalc_config.json")
MUSIC_CANDIDATES = [
    os.path.join(BASE_DIR, "music.ogg"),
    os.path.join(BASE_DIR, "music.wav"),
    os.path.join(BASE_DIR, "music.mp3"),
]
FONT_CANDIDATES = [
    os.path.join(BASE_DIR, "fonte.ttf"),
    os.path.join(BASE_DIR, "HackNerdFontMono-Regular.ttf"),
    os.path.join(BASE_DIR, "HackNerdFont-Regular.ttf"),
    os.path.join(BASE_DIR, "font.ttf"),
    "/usr/share/fonts/truetype/nerd-fonts/HackNerdFontMono-Regular.ttf",
    "/usr/share/fonts/TTF/HackNerdFontMono-Regular.ttf",
]
LOG_PATH = os.path.join(BASE_DIR, "LOG.log")
MAX_LOG_BYTES = 262144
STATUS_TIMEOUT_SEC = 2.5
AXIS_THRESHOLD = 0.7
AXIS_COOLDOWN_SEC = 0.35

DEFAULT_STATUS_MSG = "A: ok | X: del | Y: audio | L2: theme | B: quit"

BASE_PALETTES = [
    {
        "name": "Primary Red",
        "bg": (0, 0, 0),
        "primary": (235, 35, 50),
        "primary_dim": (110, 15, 25),
        "secondary": (255, 165, 0),
        "accent_cyan": (0, 225, 255),
        "accent_green": (50, 235, 110),
        "accent_magenta": (245, 65, 215),
        "accent_yellow": (255, 230, 45),
        "dot_off": (45, 20, 25),
        "text": (245, 245, 245),
        "muted": (145, 145, 160),
        "select_bg": (95, 15, 25),
        "modal_bg": (18, 18, 24),
    },
    {
        "name": "Cyan & Crimson",
        "bg": (0, 0, 0),
        "primary": (220, 30, 70),
        "primary_dim": (90, 15, 35),
        "secondary": (0, 210, 255),
        "accent_cyan": (0, 255, 200),
        "accent_green": (120, 255, 80),
        "accent_magenta": (255, 90, 150),
        "accent_yellow": (255, 215, 60),
        "dot_off": (30, 35, 50),
        "text": (240, 248, 255),
        "muted": (140, 155, 175),
        "select_bg": (115, 20, 45),
        "modal_bg": (16, 20, 28),
    },
    {
        "name": "Emerald & Ruby",
        "bg": (0, 0, 0),
        "primary": (230, 40, 40),
        "primary_dim": (85, 20, 25),
        "secondary": (30, 230, 130),
        "accent_cyan": (70, 200, 255),
        "accent_green": (60, 255, 140),
        "accent_magenta": (255, 110, 190),
        "accent_yellow": (250, 225, 55),
        "dot_off": (25, 45, 35),
        "text": (245, 250, 245),
        "muted": (140, 160, 150),
        "select_bg": (120, 25, 30),
        "modal_bg": (14, 22, 18),
    },
    {
        "name": "Gold & Scarlet",
        "bg": (0, 0, 0),
        "primary": (240, 45, 35),
        "primary_dim": (100, 25, 15),
        "secondary": (255, 210, 30),
        "accent_cyan": (60, 220, 255),
        "accent_green": (90, 240, 110),
        "accent_magenta": (255, 80, 140),
        "accent_yellow": (255, 240, 80),
        "dot_off": (50, 35, 20),
        "text": (255, 250, 235),
        "muted": (165, 150, 130),
        "select_bg": (125, 30, 20),
        "modal_bg": (22, 18, 14),
    },
    {
        "name": "Violet & Blood",
        "bg": (0, 0, 0),
        "primary": (235, 30, 60),
        "primary_dim": (95, 15, 35),
        "secondary": (185, 85, 255),
        "accent_cyan": (50, 240, 255),
        "accent_green": (80, 250, 130),
        "accent_magenta": (255, 70, 195),
        "accent_yellow": (255, 225, 50),
        "dot_off": (40, 20, 50),
        "text": (248, 242, 255),
        "muted": (155, 140, 175),
        "select_bg": (110, 20, 55),
        "modal_bg": (20, 14, 26),
    },
    {
        "name": "Dracula",
        "bg": (40, 42, 54),
        "primary": (255, 121, 198),
        "primary_dim": (68, 71, 90),
        "secondary": (189, 147, 249),
        "accent_cyan": (139, 233, 253),
        "accent_green": (80, 250, 123),
        "accent_magenta": (255, 121, 198),
        "accent_yellow": (241, 250, 140),
        "dot_off": (56, 58, 76),
        "text": (248, 248, 242),
        "muted": (98, 114, 164),
        "select_bg": (68, 71, 90),
        "modal_bg": (33, 34, 44),
    },
    {
        "name": "Nord",
        "bg": (46, 52, 64),
        "primary": (136, 192, 208),
        "primary_dim": (59, 66, 82),
        "secondary": (129, 161, 193),
        "accent_cyan": (143, 188, 187),
        "accent_green": (163, 190, 140),
        "accent_magenta": (180, 142, 173),
        "accent_yellow": (235, 203, 139),
        "dot_off": (67, 76, 94),
        "text": (236, 239, 244),
        "muted": (143, 156, 178),
        "select_bg": (67, 76, 94),
        "modal_bg": (36, 41, 51),
    },
    {
        "name": "Gruvbox Dark",
        "bg": (40, 40, 40),
        "primary": (254, 128, 25),
        "primary_dim": (60, 56, 54),
        "secondary": (250, 189, 47),
        "accent_cyan": (131, 165, 152),
        "accent_green": (184, 187, 38),
        "accent_magenta": (211, 134, 155),
        "accent_yellow": (250, 189, 47),
        "dot_off": (80, 73, 69),
        "text": (235, 219, 178),
        "muted": (168, 153, 132),
        "select_bg": (80, 73, 69),
        "modal_bg": (29, 32, 33),
    },
    {
        "name": "Catppuccin Mocha",
        "bg": (30, 30, 46),
        "primary": (203, 166, 247),
        "primary_dim": (49, 50, 68),
        "secondary": (245, 194, 231),
        "accent_cyan": (137, 220, 235),
        "accent_green": (166, 227, 161),
        "accent_magenta": (243, 139, 168),
        "accent_yellow": (249, 226, 175),
        "dot_off": (69, 71, 90),
        "text": (205, 214, 244),
        "muted": (147, 153, 178),
        "select_bg": (69, 71, 90),
        "modal_bg": (24, 24, 37),
    },
    {
        "name": "Tokyo Night",
        "bg": (26, 27, 38),
        "primary": (122, 162, 247),
        "primary_dim": (41, 46, 66),
        "secondary": (187, 154, 247),
        "accent_cyan": (125, 207, 255),
        "accent_green": (158, 206, 106),
        "accent_magenta": (247, 118, 142),
        "accent_yellow": (224, 175, 104),
        "dot_off": (52, 59, 88),
        "text": (192, 202, 245),
        "muted": (86, 95, 137),
        "select_bg": (51, 70, 124),
        "modal_bg": (22, 22, 30),
    },
    {
        "name": "Monokai Pro",
        "bg": (45, 42, 46),
        "primary": (255, 97, 136),
        "primary_dim": (64, 62, 65),
        "secondary": (255, 216, 102),
        "accent_cyan": (120, 220, 232),
        "accent_green": (169, 220, 118),
        "accent_magenta": (171, 157, 242),
        "accent_yellow": (252, 152, 103),
        "dot_off": (73, 72, 62),
        "text": (252, 252, 250),
        "muted": (147, 146, 147),
        "select_bg": (73, 72, 62),
        "modal_bg": (34, 31, 34),
    },
    {
        "name": "Solarized Dark",
        "bg": (0, 43, 54),
        "primary": (38, 139, 210),
        "primary_dim": (7, 54, 66),
        "secondary": (42, 161, 152),
        "accent_cyan": (42, 161, 152),
        "accent_green": (133, 153, 0),
        "accent_magenta": (211, 54, 130),
        "accent_yellow": (181, 137, 0),
        "dot_off": (24, 68, 80),
        "text": (238, 232, 213),
        "muted": (131, 148, 150),
        "select_bg": (7, 54, 66),
        "modal_bg": (0, 33, 43),
    },
]


def _build_palettes():
    out = []
    for p in BASE_PALETTES:
        item = dict(p)
        if "btn_bg" not in item:
            item["btn_bg"] = item.get("modal_bg", item["bg"])
        out.append(item)
    return out


PALETTES = _build_palettes()

L_KEYS = set([])
R_KEYS = set([])

KEY_ACTIONS = {
    273: "UP",
    274: "DOWN",
    276: "LEFT",
    275: "RIGHT",
    32: "A",
    13: "A",
    306: "B",
    304: "X",
    308: "MUTE",
    9: "THEME",
    118: "THEME",
}

JOY_ACTIONS = {
    10: "THEME",
}

JOY_AXIS_ACTIONS = {
    2: "THEME",
}

KEYPAD = [
    ["7", "8", "9", "/", "C"],
    ["4", "5", "6", "*", "("],
    ["1", "2", "3", "-", ")"],
    ["0", ".", "^", "+", "="],
]

SAFE_ENV = {
    "abs": abs,
    "round": round,
    "min": min,
    "max": max,
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log10,
    "ln": math.log,
    "pi": math.pi,
    "e": math.e,
}


def _find_font_path():
    for path in FONT_CANDIDATES:
        if os.path.isfile(path):
            return path
    return None


def _load_font(font_path, size):
    if font_path:
        try:
            return pygame.font.Font(font_path, size)
        except Exception:
            pass
    try:
        return pygame.font.Font(pygame.font.get_default_font(), size)
    except Exception:
        return pygame.font.SysFont(None, size)


def draw_keypad_symbol(surface, label, bx, by, btn_w, btn_h, color, font_btn):
    cx = bx + (btn_w // 2)
    cy = by + (btn_h // 2)

    if label == "/":
        pygame.draw.line(surface, color, (cx - 8, cy), (cx + 8, cy), 3)
        pygame.draw.circle(surface, color, (cx, cy - 8), 2)
        pygame.draw.circle(surface, color, (cx, cy + 8), 2)
        return

    if label == "-":
        pygame.draw.line(surface, color, (cx - 8, cy), (cx + 8, cy), 3)
        return

    display_lbl = "x" if label == "*" else label
    txt_s = font_btn.render(display_lbl, True, color)
    surface.blit(
        txt_s,
        (bx + (btn_w - txt_s.get_width()) // 2, by + (btn_h - txt_s.get_height()) // 2),
    )


def draw_expr_text(surface, expr, x, y, color, font_expr):
    cur_x = x
    h = font_expr.get_height()
    cy = y + (h // 2)
    for ch in expr:
        if ch == "/":
            pygame.draw.line(surface, color, (cur_x + 2, cy), (cur_x + 14, cy), 2)
            pygame.draw.circle(surface, color, (cur_x + 8, cy - 6), 2)
            pygame.draw.circle(surface, color, (cur_x + 8, cy + 6), 2)
            cur_x += 18
        elif ch == "-":
            pygame.draw.line(surface, color, (cur_x + 2, cy), (cur_x + 14, cy), 2)
            cur_x += 18
        else:
            glyph = "x" if ch == "*" else ch
            s = font_expr.render(glyph, True, color)
            surface.blit(s, (cur_x, y))
            cur_x += s.get_width()


def get_battery_pct():
    try:
        if os.path.isfile("/tmp/percBat"):
            with open("/tmp/percBat", "r") as f:
                raw = f.read().strip()
            if raw:
                return max(0, min(100, int(float(raw))))
    except Exception:
        pass

    base_dir = "/sys/class/power_supply"
    entries = []
    try:
        if os.path.isdir(base_dir):
            for entry in sorted(os.listdir(base_dir)):
                entries.append(os.path.join(base_dir, entry))
    except Exception:
        pass

    extra_paths = [
        "/sys/class/power_supply/battery",
        "/sys/class/power_supply/BAT0",
        "/sys/class/power_supply/BAT1",
        "/sys/class/power_supply/axp20x-battery",
        "/sys/devices/platform/soc/soc:battery/power_supply/battery",
    ]
    for p in extra_paths:
        if p not in entries:
            entries.append(p)

    for path in entries:
        cap_file = os.path.join(path, "capacity")
        if os.path.isfile(cap_file):
            try:
                with open(cap_file, "r") as f:
                    raw = f.read().strip()
                if raw:
                    return max(0, min(100, int(float(raw))))
            except Exception:
                continue

    return None


def _trim_log_if_needed(path, max_bytes=MAX_LOG_BYTES):
    try:
        if not os.path.isfile(path):
            return
        size = os.path.getsize(path)
        if size <= max_bytes:
            return
        keep_from = size - (max_bytes // 2)
        with open(path, "rb") as f:
            f.seek(keep_from)
            tail = f.read()
        nl = tail.find("\n")
        if nl != -1:
            tail = tail[nl + 1 :]
        with open(path, "wb") as f:
            f.write(tail)
    except Exception:
        pass


def log_input_event(event):
    try:
        line = None
        if event.type == pygame.KEYDOWN:
            line = "EVT KEYDOWN key=%s mod=%s\n" % (event.key, event.mod)
        elif event.type == pygame.JOYBUTTONDOWN:
            line = "EVT JOYBTN joy=%s btn=%s\n" % (event.joy, event.button)
        elif event.type == pygame.JOYHATMOTION:
            line = "EVT JOYHAT joy=%s hat=%s val=%s\n" % (event.joy, event.hat, event.value)
        elif event.type == pygame.JOYAXISMOTION and abs(event.value) > 0.5:
            line = "EVT JOYAXIS joy=%s axis=%s val=%.2f\n" % (
                event.joy,
                event.axis,
                event.value,
            )
        if line:
            _trim_log_if_needed(LOG_PATH, MAX_LOG_BYTES)
            lf = open(LOG_PATH, "a")
            lf.write(line)
            lf.flush()
            lf.close()
    except Exception:
        pass


def load_saved_config():
    cfg = {"palette_idx": 0, "mute_music": False}
    try:
        if os.path.isfile(CONFIG_PATH):
            with open(CONFIG_PATH, "r") as f:
                data = json.load(f)
            p_idx = int(data.get("palette_idx", 0))
            if 0 <= p_idx < len(PALETTES):
                cfg["palette_idx"] = p_idx
            cfg["mute_music"] = bool(data.get("mute_music", False))
    except Exception:
        pass
    return cfg


def save_config(palette_idx, mute_music):
    try:
        with open(CONFIG_PATH, "w") as f:
            json.dump(
                {
                    "palette_idx": int(palette_idx),
                    "mute_music": bool(mute_music),
                },
                f,
            )
    except Exception:
        pass


def _find_music_file():
    for candidate in MUSIC_CANDIDATES:
        if os.path.isfile(candidate):
            return candidate
    return None


def _init_mixer_safely():
    for freq, buf in [(48000, 1024), (44100, 1024), (22050, 1024)]:
        try:
            if pygame.mixer.get_init():
                pygame.mixer.quit()
            pygame.mixer.init(frequency=freq, size=-16, channels=2, buffer=buf)
            if pygame.mixer.get_init():
                return True
        except Exception:
            try:
                pygame.mixer.quit()
            except Exception:
                pass
            continue
    return False


def init_optional_music(muted):
    mpath = _find_music_file()
    if not mpath:
        return False
    if not _init_mixer_safely():
        return False
    try:
        pygame.mixer.music.load(mpath)
        pygame.mixer.music.set_volume(0.0 if muted else 0.7)
        pygame.mixer.music.play(-1)
        return True
    except Exception:
        try:
            pygame.mixer.quit()
        except Exception:
            pass
        return False


def stop_optional_music():
    try:
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
    except Exception:
        pass


def count_digits(text):
    return sum(1 for ch in text if ch.isdigit())


def can_insert_token(expr, token):
    if len(token) == 1 and token.isdigit():
        parts = (
            expr.replace("^", "+")
            .replace("+", "+")
            .replace("-", "+")
            .replace("*", "+")
            .replace("/", "+")
            .replace("(", "+")
            .replace(")", "+")
            .split("+")
        )
        current = parts[-1] if parts else ""
        return count_digits(current) < MAX_DIGITOS
    return True


def format_result(val):
    if isinstance(val, float):
        if math.isnan(val) or math.isinf(val):
            return "Error"
        if val.is_integer() and abs(val) < (10 ** MAX_DIGITOS):
            return str(int(val))
        if abs(val) >= (10 ** MAX_DIGITOS) or (0 < abs(val) < 1e-7):
            return "{0:.7e}".format(val)
        txt = "{0:.12f}".format(val).rstrip("0").rstrip(".")
        if len(txt.replace("-", "").replace(".", "")) > MAX_DIGITOS:
            return "{0:.7e}".format(val)
        return txt if txt else "0"

    txt_int = str(val)
    if len(txt_int.lstrip("-")) > MAX_DIGITOS:
        return "{0:.7e}".format(float(val))
    return txt_int


def eval_expr(expr):
    cleaned = expr.replace("^", "**").strip()
    if not cleaned:
        return "0"
    try:
        res = eval(cleaned, {"__builtins__": {}}, SAFE_ENV)
        return format_result(res)
    except ZeroDivisionError:
        return "Error: Div/0"
    except Exception:
        return "Error"


class CalcState(object):
    def __init__(self):
        self.expr = ""
        self.result = "0"
        self.row = 0
        self.col = 0

    def backspace(self):
        if self.expr:
            self.expr = self.expr[:-1]

    def clear_all(self):
        self.expr = ""
        self.result = "0"

    def press_token(self, token):
        if token == "C":
            self.clear_all()
            return None
        if token == "=":
            self.result = eval_expr(self.expr)
            if self.result.startswith("Error"):
                return "Error"
            return "OK"
        if can_insert_token(self.expr, token):
            self.expr += token
        return None


def main():
    _trim_log_if_needed(LOG_PATH, MAX_LOG_BYTES)
    pygame.init()
    pygame.joystick.init()
    for i in range(pygame.joystick.get_count()):
        try:
            js = pygame.joystick.Joystick(i)
            js.init()
        except Exception:
            pass

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(APP_NAME)
    clock = pygame.time.Clock()

    font_path = _find_font_path()
    font_title = _load_font(font_path, 24)
    font_expr = _load_font(font_path, 24)
    font_res = _load_font(font_path, 36)
    font_btn = _load_font(font_path, 24)
    font_small = _load_font(font_path, 15)

    cfg = load_saved_config()
    palette_idx = cfg["palette_idx"]
    mute_music = cfg["mute_music"]
    save_config(palette_idx, mute_music)

    music_loaded = init_optional_music(mute_music)
    state = CalcState()

    bat_pct = get_battery_pct()
    last_bat_refresh = time.time()

    status_msg = DEFAULT_STATUS_MSG
    status_expires = 0.0
    last_axis_time = {"THEME": 0.0}

    def set_status(msg, duration=STATUS_TIMEOUT_SEC):
        return msg, time.time() + duration

    running = True
    while running:
        now = time.time()
        pal = PALETTES[palette_idx]

        if now - last_bat_refresh >= 2.0:
            bat_pct = get_battery_pct()
            last_bat_refresh = now

        if status_expires > 0.0 and now >= status_expires:
            status_msg = DEFAULT_STATUS_MSG
            status_expires = 0.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_config(palette_idx, mute_music)
                running = False
                break

            log_input_event(event)

            action = None
            if event.type == pygame.KEYDOWN:
                if event.key in L_KEYS or event.key in R_KEYS:
                    action = None
                else:
                    action = KEY_ACTIONS.get(event.key)
            elif event.type == pygame.JOYBUTTONDOWN:
                action = JOY_ACTIONS.get(event.button)
            elif event.type == pygame.JOYHATMOTION and event.value:
                hx, hy = event.value
                if hy > 0:
                    action = "UP"
                elif hy < 0:
                    action = "DOWN"
                elif hx < 0:
                    action = "LEFT"
                elif hx > 0:
                    action = "RIGHT"
            elif event.type == pygame.JOYAXISMOTION:
                ax_act = JOY_AXIS_ACTIONS.get(event.axis)
                if ax_act and abs(event.value) >= AXIS_THRESHOLD:
                    if (now - last_axis_time.get(ax_act, 0.0)) >= AXIS_COOLDOWN_SEC:
                        last_axis_time[ax_act] = now
                        action = ax_act

            if not action:
                continue

            try:
                if action == "UP":
                    state.row = (state.row - 1) % len(KEYPAD)
                    state.col = min(state.col, len(KEYPAD[state.row]) - 1)
                elif action == "DOWN":
                    state.row = (state.row + 1) % len(KEYPAD)
                    state.col = min(state.col, len(KEYPAD[state.row]) - 1)
                elif action == "LEFT":
                    state.col = (state.col - 1) % len(KEYPAD[state.row])
                elif action == "RIGHT":
                    state.col = (state.col + 1) % len(KEYPAD[state.row])
                elif action == "X":
                    state.backspace()
                elif action == "MUTE":
                    if not music_loaded:
                        status_msg, status_expires = set_status(
                            "No audio.", 2.0
                        )
                    else:
                        mute_music = not mute_music
                        try:
                            pygame.mixer.music.set_volume(0.0 if mute_music else 0.7)
                        except Exception:
                            pass
                        save_config(palette_idx, mute_music)
                        status_msg, status_expires = set_status(
                            "Audio: %s" % ("MUTED" if mute_music else "ON"),
                            2.0,
                        )
                elif action == "A":
                    tok = KEYPAD[state.row][state.col]
                    ev_res = state.press_token(tok)
                    if ev_res == "Error":
                        status_msg, status_expires = set_status("Error", 2.0)
                    elif ev_res == "OK":
                        status_msg, status_expires = set_status("Calculated", 1.5)
                elif action == "THEME":
                    palette_idx = (palette_idx + 1) % len(PALETTES)
                    pal = PALETTES[palette_idx]
                    save_config(palette_idx, mute_music)
                    status_msg, status_expires = set_status(
                        "Theme: %s" % pal["name"], 2.5
                    )
                elif action == "B":
                    save_config(palette_idx, mute_music)
                    running = False
                    break
            except Exception:
                state.result = "Error"
                status_msg, status_expires = set_status("Error", 2.0)

        if not running:
            break

        pal = PALETTES[palette_idx]
        screen.fill(pal["bg"])

        # Top title bar
        pygame.draw.rect(screen, pal["primary_dim"], (0, 0, WIDTH, 36))
        pygame.draw.line(screen, pal["primary"], (0, 36), (WIDTH, 36), 2)
        screen.blit(font_title.render(APP_NAME, True, pal["primary"]), (14, 6))

        bat_label = ("B: %d%%" % bat_pct) if bat_pct is not None else "B: N/A"
        audio_tag = "MUTED" if mute_music else ("AUDIO" if music_loaded else "NO-AUDIO")
        right_info = font_small.render(
            "%s | %s | %s" % (bat_label, audio_tag, pal["name"]),
            True,
            pal["secondary"],
        )
        screen.blit(right_info, (WIDTH - right_info.get_width() - 12, 11))

        # Input display (backspace with X)
        pygame.draw.rect(screen, pal["primary"], (12, 44, WIDTH - 24, 112), 1)
        draw_expr_text(screen, state.expr, 22, 54, pal["text"], font_expr)
        cur_hint = font_small.render(
            "Digits: %d (Max %d)" % (len(state.expr), MAX_DIGITOS),
            True,
            pal["muted"],
        )
        screen.blit(cur_hint, (22, 124))

        res_color = pal["primary"] if state.result.startswith("Error") else pal["accent_green"]
        res_surf = font_res.render(state.result, True, res_color)
        screen.blit(res_surf, (WIDTH - res_surf.get_width() - 24, 96))

        # Keypad grid
        grid_top = 166
        cols_n = len(KEYPAD[0])
        rows_n = len(KEYPAD)
        pad_x = 12
        gap = 8
        btn_w = (WIDTH - (pad_x * 2) - (gap * (cols_n - 1))) // cols_n
        btn_h = (HEIGHT - 36 - grid_top - (gap * (rows_n - 1))) // rows_n

        for r_i, row_items in enumerate(KEYPAD):
            for c_i, label in enumerate(row_items):
                bx = pad_x + c_i * (btn_w + gap)
                by = grid_top + r_i * (btn_h + gap)
                is_sel = (r_i == state.row and c_i == state.col)

                bg_c = pal["select_bg"] if is_sel else pal["btn_bg"]
                bd_c = pal["accent_yellow"] if is_sel else pal["primary_dim"]
                pygame.draw.rect(screen, bg_c, (bx, by, btn_w, btn_h))
                pygame.draw.rect(screen, bd_c, (bx, by, btn_w, btn_h), 2 if is_sel else 1)

                if label == "=":
                    lbl_c = pal["accent_green"]
                elif label == "C":
                    lbl_c = pal["primary"]
                elif label in ("/", "*", "-", "+", "^"):
                    lbl_c = pal["accent_cyan"]
                else:
                    lbl_c = pal["text"]

                draw_keypad_symbol(screen, label, bx, by, btn_w, btn_h, lbl_c, font_btn)

        # Footer
        footer_y = HEIGHT - 30
        pygame.draw.line(screen, pal["primary"], (0, footer_y - 4), (WIDTH, footer_y - 4), 2)
        status_col = pal["primary"] if status_msg == "Error" else pal["accent_cyan"]
        screen.blit(font_small.render(status_msg, True, status_col), (14, footer_y + 3))

        pygame.display.flip()
        clock.tick(FPS)

    stop_optional_music()
    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
