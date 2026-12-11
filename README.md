# h26_h1_2 - Rúlletta

## Inngangur: 
Fjölnir Sveinsson, Lev Kramarenko og Lúkas Garpur Auðunsson

## Spilareglur: 
[REGLUR.MD](https://github.com/Bordspil/h26_h1_2/blob/main/REGLUR.md)

## Kóði: 
    from time import*
    from neopixel import NeoPixel
    from random import *
    from machine import Pin
    from machine import Pin, SoftI2C  
    from I2C_LCD import
    
    
    neo = NeoPixel(Pin(10),45)
    decel = 2
    bid = 25
    tala = randint(0,44)
    decelspd = 1    
    talades = 0 #tala fyrir design
    
    takki = Pin(12, Pin.IN, Pin.PULL_UP)
    takki_stada = False
    
    
    while True:
        takki_stada = False
        decel = 2
        decelspd = 1    
        bid = 25
    
        if takki.value() == 0:
        
            for i in range(45):
                                #Fyrsta design keyrir 45x
                 
                des = choice([0,255])
                des2 = choice([0,255])
                des3 = choice([0,255])
               
                neo[i] = (des,des2,des3)
                neo.write()
    
               
                sleep_ms(bid)
                if i % 5 == 0:
                    bid += decel
                    decel += decelspd
                 
    
                neo.fill([0,0,0])
                neo.write()
               
               
         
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
    
            tala = randint(0,35) #vinningstala
    
            for i in range(tala+1): #keyrir þangað til að neopixeel ljósið er komið á vinningsnúmerið
    
                neo.fill([0,0,0])
                neo[i] = (des,des2,des3)
                neo.write()
                sleep_ms(bid)
                bid += decel
                decel += decelspd
    
            neo.fill([0,0,0])
            neo[tala] = (nr,nr2,nr3) #vinningstala með random lit
            neo.write()
    
            sleep_ms(3000)
    
            neo[tala] = [0,0,0]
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
    
        # Skoðaðu skrána LCD_API.py til að kynna þér önnur föll sem
        # hægt er að nota með LCD skjánum

## Myndefni:
![Pappírsfrumgerð](https://github.com/Bordspil/h26_h1_2/blob/main/img/blueprint.jpg)
- ljósmyndir af borðspili, leikmunum ásamt spurningum eða spilastokk (ef það á við).
- ljósmynd inní kassa (bakhlið) af ESP32 og tengingum.

## Myndband: 

## Hönnunarskrár:
- [Borðspil](https://github.com/Bordspil/h26_h1_2/blob/main/svg)
- [Leikmunir](https://github.com/Bordspil/h26_h1_2/blob/main/leikmunir)
