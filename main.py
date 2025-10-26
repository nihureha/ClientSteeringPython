from client import *
from accessPoint import *
from alg import *

accessPoints = [
    AccessPoint("AP1", "2.4GHz", -65, 0.3, 10), 
    AccessPoint("AP2", "5GHz", -70, 0.2, 5),
    AccessPoint("AP4", "6GHz", -68, 0.15, 3),
    AccessPoint("AP3", "5GHz", -60, 0.4, 15)
]

c1 = Client("C1", "AP1", "2.4GHz", -75)

print(useAlg(client=c1, accessPoints=accessPoints))