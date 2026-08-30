import board
import busio

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.encoder import EncoderHandler
from kmk.modules.layers import Layers
from kmk.extensions.peg_rgb_matrix import Rgb_matrix, Rgb_matrix_data, AnimationModes
from kmk.extensions.peg_oled_Display import Oled, OledData, OledDisplayMode, OledReactionType

keyboard = KMKKeyboard()

# -------------------------------------------------------------------------
# 1. HARDWARE MATRIX CONFIGURATION (Col2Row)
# -------------------------------------------------------------------------
# 4 Columns: D1, D2, D3, D6 | 2 Rows: D7, D8
keyboard.col_pins = (board.D1, board.D2, board.D3, board.D6)
keyboard.row_pins = (board.D7, board.D8)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# -------------------------------------------------------------------------
# 2. MODULES: LAYERS & ROTARY ENCODER
# -------------------------------------------------------------------------
layers_ext = Layers()
encoder_handler = EncoderHandler()
keyboard.modules.extend([layers_ext, encoder_handler])

# Rotary Encoder pins: A = D9, B = D10 (Switch is mapped in matrix)
encoder_handler.pins = (
    (board.D9, board.D10, None, False),
)

# -------------------------------------------------------------------------
# 3. EXTENSION: 7x SK6812MINI-E RGB LIGHTING
# -------------------------------------------------------------------------
rgb = Rgb_matrix(
    pixel_pin=board.D0,
    num_pixels=7,
    rgb_order=(1, 0, 2),  # GRB order for SK6812
    val_limit=180,
    val_default=100,
    hue_default=0,
    sat_default=255,
    animation_mode=AnimationModes.BREATHING,
    animation_speed=3,
)
keyboard.extensions.append(rgb)

# -------------------------------------------------------------------------
# 4. EXTENSION: 0.91" 128x32 OLED DISPLAY
# -------------------------------------------------------------------------
oled_bus = busio.I2C(board.D5, board.D4)

oled_ext = Oled(
    OledData(
        image={
            OledReactionType.STATIC: ["Companion Keys", "Hack Club Active"]
        }
    ),
    toDisplay=OledDisplayMode.TXT,
    i2c=oled_bus,
    device_address=0x3C,
)
keyboard.extensions.append(oled_ext)

# -------------------------------------------------------------------------
# 5. KEYMAP & LAYER DEFINITIONS
# -------------------------------------------------------------------------
# Physical Layout Grid:
# [ SW1 ] [ SW2 ] [ SW3 ] [ SW8 (Encoder Press) ]
# [ SW4 ] [ SW5 ] [ SW6 ] [ SW7 ]

keyboard.keymap = [
    # LAYER 0: Productivity / Number Pad
    [
        KC.N1,        KC.N2,        KC.N3,        KC.MO(1),      # Press knob to jump to Media Layer
        KC.N4,        KC.N5,        KC.N6,        KC.MO(2),      # SW7 jumps to RGB Config Layer
    ],

    # LAYER 1: Media & Navigation
    [
        KC.MEDIA_PREV_TRACK, KC.MEDIA_PLAY_PAUSE, KC.MEDIA_NEXT_TRACK, KC.TRNS,
        KC.COPY,             KC.PASTE,            KC.SCREENSHOT,       KC.TRNS,
    ],

    # LAYER 2: RGB & System Controls
    [
        KC.RGB_TOG,   KC.RGB_MODE_FORWARD, KC.RGB_HUI,   KC.TRNS,
        KC.RGB_SAI,   KC.RGB_VAI,          KC.RGB_ANI,   KC.TRNS,
    ],
]

# Encoder Rotation behaviors per Layer:
# Layer 0: Volume Down / Volume Up
# Layer 1: Page Down / Page Up (or Zoom Out / In)
# Layer 2: Brightness Down / Brightness Up
encoder_handler.map = [
    ((KC.VOLD, KC.VOLU),),               # Layer 0
    ((KC.PGDN, KC.PGUP),),               # Layer 1
    ((KC.RGB_VAD, KC.RGB_VAI),),         # Layer 2
]

if __name__ == '__main__':
    keyboard.go()