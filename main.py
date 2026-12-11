from time import*
from neopixel import NeoPixel
from random import *
from machine import Pin, SoftI2C, PWM
from I2C_LCD import I2cLcd

neo = NeoPixel(Pin(10),45)
decel = 2
bid = 25
tala = randint(0,44)
decelspd = 1    
talades = 0 #tala fyrir design

takki = Pin(12, Pin.IN, Pin.PULL_UP)
ljos = Pin(9, Pin.OUT)
takki_stada = False
ljos.on()

buzzer = PWM(Pin(3))
buzzer.duty_u16(0)

while True:
    takki_stada = False
    decel = 2
    decelspd = 1    
    bid = 25

    if takki.value() == 0:
        ljos.off()

        for i in range(45):
                            #Fyrsta design keyrir 45x

            des = choice([0,255])
            des2 = choice([0,255])
            des3 = choice([0,255])

            neo[i] = (des,des2,des3)
            neo.write()

            buzzer.freq((20 * i) + 50)
            buzzer.duty_u16(1000)

            sleep_ms(bid)
            if i % 5 == 0:
                bid += decel
                decel += decelspd


            neo.fill([0,0,0])
            neo.write()

            buzzer.duty_u16(0)

        talades = 0 #resetar tölunni í design

          #random litur
        des = choice([0,255])
        des2 = choice([0,255])
        des3 = choice([0,255])

        #random litur
        nr = choice([0,255])
        nr2 = choice([0,255])
        nr3 = choice([0,255])
        takki_stada = True

    if takki_stada == True:

        board = [
            39, 4, 13, 22, 31,
            40, 5, 14, 23, 32,
            41, 6, 15, 24, 33,
            42, 7, 16, 25, 34,
            43, 8, 17, 26, 35,
            44, 9, 18, 27, 36,
            45, 1, 10, 19, 28,
            37, 2, 11, 20, 29,
            38, 3, 12, 21, 30
        ]

        tala = choice(board)
        pos = board.index(tala) + 1

        for i in range(pos): #keyrir þangað til að neopixeel ljósið er komið á vinningsnúmerið

            neo.fill([0,0,0])
            neo[i] = (des,des2,des3)
            neo.write()

            buzzer.freq((20 * i) + 50)
            buzzer.duty_u16(20000)

            sleep_ms(bid)
            buzzer.duty_u16(0)
            bid += decel
            decel += decelspd

        neo.fill([0,0,0])
        neo[pos-1] = (nr,nr2,nr3) #vinningstala með random lit
        neo.write()

        sleep_ms(3000)

        neo[pos-1] = [0,0,0]
        neo.write()

        sleep_ms(1000)

        # speaker eftir



# Skjárinn nota I2C tengingu til að tala við ESP
        i2c = SoftI2C(scl=Pin(13), sda=Pin(14), freq=400000)
        # print(i2c.scan()) # sýnir addressurnar á skjáunum sem eru tengdir við 13 og 14
        lcd = I2cLcd(i2c, 39, 2, 16)
        # EÐA ef þú færð villu á línuna hér fyrir ofan
        # lcd = I2cLcd(i2c, 39, 2, 16)

        # Færi bendilinn í staf nr. 0 og línu nr. 0
        lcd.move_to(0, 0)
        lcd.putstr("Vinningstalan er:")
        # Færi bendilinn í staf nr. 0 og línu nr. 1
        lcd.move_to(0, 1)
        lcd.putstr(f"{tala}")
        ljos.on()

    # Skoðaðu skrána LCD_API.py til að kynna þér önnur föll sem
    # hægt er að nota með LCD skjánum