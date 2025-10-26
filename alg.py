from client import Client
from accessPoint import AccessPoint


def useAlg(client, accessPoints):
    print("test")
    currentAp = None

    for ap in accessPoints:
        if (ap.id == client.currAp):
            currentAp = ap
            break

    if currentAp is None:
        return

    if currentAp.rssi < -70 or currentAp.channelUtilization > 0.5:
        return
    

    bestAp = accessPoints[0]
    maxScore = -1

    for ap in accessPoints:
        normalizedRSSI = (ap.rssi + 100) / 50
        normalizedChannelUtilization = 1 - ap.channelUtilization
        normalizedLoad = 1 - (ap.load - 50)

        score = normalizedChannelUtilization + normalizedLoad + normalizedRSSI

        print(f"the score is {score}")
        if maxScore < score:
            maxScore = score
            bestAp = ap


    client.changeConnection(bestAp.id, bestAp.band, bestAp.rssi);
    return str(bestAp)