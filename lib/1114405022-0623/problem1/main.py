from machine import Pin, SPI
import ili9341
from fonts import draw_title

# Hardware Configuration
SPI_SCK = 18
SPI_MOSI = 23
TFT_CS = 5
TFT_DC = 17

# Color for student 1114405022: Yellow ("黃")
# 先用驅動算出黃色，再手動反轉位元組以適應 fonts.py 的 swap 機制
_tmp_yellow = ili9341.color565(255, 255, 0)
YELLOW = ((_tmp_yellow & 0xFF) << 8) | ((_tmp_yellow & 0xFF00) >> 8)
BLACK = ili9341.color565(0, 0, 0)

# Initialize SPI and ILI9341
spi = SPI(2, baudrate=40_000_000, sck=Pin(SPI_SCK), mosi=Pin(SPI_MOSI))
cs = Pin(TFT_CS, Pin.OUT)
dc = Pin(TFT_DC, Pin.OUT)
display = ili9341.ILI9341(spi, cs=cs, dc=dc)

def main():
    print("--- Program Starting ---")
    print(f"Using Color: {hex(YELLOW)}")
    # Clear screen
    print("Clearing screen...")
    display.fill(BLACK)
    
    # 標題：「大城北游泳池空汙偵測」
    # 依照要求書：5字 x 2列，水平置中
    # x = (240 - 5 * 32) / 2 = 40
    print("Drawing title (5x2 centered) in YELLOW...")
    draw_title(display, x=40, y=100, color=YELLOW, scale=1, per_row=5)
    print("--- Drawing Finished ---")

if __name__ == "__main__":
    main()
