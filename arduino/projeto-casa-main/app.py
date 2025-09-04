from pyfirmata import Arduino, util
import time



class Arduino:
    def __init__(self, configuration_arduino: dict):
        
        self.ligado = 1
        self.desligado = 0

        self.board = Arduino(configuration_arduino.get('PORT_COM', 'COM5'))

    def piscar_leds(self, quantidade: int, pin: int):

        for i in range(quantidade):
            self.board.digital[pin].write(self.ligado)
            time.sleep(2)
            self.board.digital[pin].write(self.desligado)


arduino = Arduino({'PORT_COM', 'COM6'})
arduino.piscar_leds(10, 3)