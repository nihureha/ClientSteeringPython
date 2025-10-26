class AccessPoint:

    def __init__(self, id, band, rssi, channelUtilization, load):
        self.id = id
        self.band = band
        self.rssi = rssi
        self.channelUtilization = channelUtilization
        self.load = load
    
    def __str__(self):
        return f"Band: {self.band}, RSSI: {self.rssi}, Channel Utilization: {self.channelUtilization}, Load: {self.load}"
