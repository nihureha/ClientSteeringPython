class Client:

    def __init__(self, id, currAp, currBand, currRssi):
        self.id = id
        self.currAp = currAp
        self.currBand = currBand
        self.currRssi = currRssi


    def describe(self):
        print(f"ID: {self.id}, Band: {self.currBand}, RSSI: {self.currRSSI}")

    
    def changeConnection(self, newAp, newBand, newRssi):
        self.currAp = newAp
        self.currBand = newBand
        self.currRssi = newRssi
    
    def __str__(self):
        return f"AP: {self.currAp}, Band: {self.currBand}, RSSI: {self.currRssi}"