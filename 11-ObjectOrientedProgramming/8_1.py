class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = list(channels_list)

    def show_channels(self):
        print("Channel list:")
        if not self.channels:
            print("No channels available.")
        else:
            for idx, channel in enumerate(self.channels, start=1):
                print(f"{idx}. {channel}")

    def increase_volume(self):
        if self.volume < 10:
            self.volume += 1

    def decrease_volume(self):
        if self.volume > 0:
            self.volume -= 1

    def show_status(self):
        if not self.is_on:
            print("TV is off")
        else:
            status = f"TV is on, channel {self.channel_no}"
            if 1 <= self.channel_no <= len(self.channels):
                status += f" ({self.channels[self.channel_no - 1]})"
            status += f", volume: {self.volume}"
            print(status)
