# ESP32 顯示
#專案中所有匯入原始碼的宣告。
from machine import Pin
import time

#變數宣告
data  = Pin(23, Pin.OUT)           # 使用MM74HC164N pins 1 & 2 (A & B)
clock = Pin(18, Pin.OUT)           # pin 8 (CLK)
reset = Pin(19, Pin.OUT, value=1)  # pin 9 (CLR), 保持在高電位，以維持晶片運作

PATTERNS = (
    #基於七段顯示
    # dp-g-f-e-d-c-b-a
    0b00111111,  # 0
    0b00000110,  # 1
    0b01011011,  # 2
    0b01001111,  # 3
    0b01100110,  # 4
    0b01101101,  # 5
    0b01111101,  # 6
    0b00000111,  # 7
    0b01111111,  # 8
    0b01101111,  # 9
)

def display_digit(num):
    for i in range(7, -1, -1):     # MSB先
        #從PATTERNS[num]中取出第i個位元（0 或 1），並設定資料接腳的數值
        # FALSE = 0 & 1, TRUE = 1 & 1
        data.value((PATTERNS[num] >> i) & 1)
        
        #用於同步的時脈脈衝
        clock.value(1)
        clock.value(0)
        

while True:
    #需要顯示 0 到 9 的數字
    for i in range(10):        
        display_digit(i)
        #設定顯示的延遲時間
        time.sleep(1)
