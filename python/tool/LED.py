class LED:
    def __init__(self, link):
        self.link = link
        self.switch = "OFF"

    def on(self):
        if self.switch == "ON":
            print(f"LED at {self.link} is now ON.")

    def off(self):
        if self.switch == "OFF":
            print(f"LED at {self.link} is now OFF.")

led1 = LED("GPIO_NUM_1", "OFF")
led1.on()
