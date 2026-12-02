from google.transit import gtfs_realtime_pb2
import requests
import math
import geopy.distance
def getVals():
    feed = gtfs_realtime_pb2.FeedMessage()
    hdr ={
        # Request headers
        'Cache-Control': 'no-cache',
        'api_key': 'f2a9b8b684b14388b90c185b0fe9449a',
        }
    response = requests.get('https://api.wmata.com/gtfs/rail-gtfsrt-vehiclepositions.pb', headers=hdr)

    feed.ParseFromString(response.content)
    entityList = []
    for entity in feed.entity:
        #print(entity)
        entityList.append(entity)
    
    return entityList


class Train():

    STATIONS = (
        ("Glenmont", 39.061870, -77.053711),
        ("Wheaton", 39.038690, -77.050274),
        ("Forest Glen", 39.015448, -77.042947),
        ("Silver Spring", 38.993700, -77.031206),
        ("Takoma", 38.975509, -77.017857),
        ("Fort Totten", 38.951667, -77.002136),
        ("Brookland", 38.933247, -76.994527),
        ("Rhode Island Av", 38.920848, -76.995962),
        ("NoMa - Galla", 38.905787, -77.003649),
        ("Union Station", 38.897780, -77.007099),
        ("Judiciary Sq", 38.897216, -77.017576),
        ("Gallery Place", 38.898381, -77.021748),
        ("Metro Center", 38.898355, -77.028069),
        ("CURVE_ADJ_1", 38.899046, -77.035574),
        ("Farragut North", 38.903133, -77.039563),
        ("Dupont Circle", 38.911032, -77.044226),
        ("Woodley Park", 38.924556, -77.052086),
        ("Cleveland Park", 38.936122, -77.058803),
        ("Van Ness", 38.944543, -77.063647),
        ("Tenlytown", 38.948062, -77.079300),
        ("Friendship Heights", 38.961058, -77.085815),
        ("Bethedsda", 38.984204, -77.093985),
        ("Medical Center", 38.999190, -77.096825),
        ("Grosvenor", 39.029080, -77.103812),
        ("North Bethedsda", 39.047607, -77.112731),
        ("Twinbrook", 39.062382, -77.120912),
        ("Rockville", 39.084218, -77.146242),
        ("Shady Grove", 39.119964, -77.164687)
    )


    def __init__(self, latitude, longitude, trip_id, color):
        self.latitude = latitude
        self.longitude = longitude
        self.trip_id = trip_id
        self.color = color
        self.active = True
        #init these with a default value so that processing power is not used to generate the mappings every time
        self.x = -1
        self.y = -1
        self.station = ''
        if self.color not in ["RED", "BLUE", "YELLOW", "ORANGE", "SILVER", "GREEN"]:
            self.color = "N/A"
            self.active = False
        
    def __str__(self):
        extra = ''
        if self.station == '':
            extra = "\n---- STATION NOT YET CALC ----"
        else:
            extra= "\nStation: "+self.station
        return (
        '\n-------------------------------\n\n'+
        "This is a "+ self.color + " line train\n"+
        'Latitude: '+str(self.latitude)+
        "\nLongitude: "+ str(self.longitude)+
        extra+
        "\nTrip ID: "+ self.trip_id+
        '\n\n--------------------------------'
        )
        
    def getStation(self):
        #we will define x/y1 as the train's long/lat, and x/y2 as the station's long/lat.
        x1 = self.longitude
        y1 = self.latitude
        trainobj = (x1, y1)
        bestDist = [99999999, ""]
        for station in Train.STATIONS:
            x2 = station[2]
            y2 = station[1]
            stationobj = (x2, y2)
            dist = geopy.distance.geodesic(trainobj, stationobj)
            #rint(dist)
            if dist < bestDist[0]:
                bestDist[0] = dist
                bestDist[1] = station[0]
        #print("BestDist:", str(bestDist[0]), "Station:", bestDist[1])    
        self.station = bestDist[1]


        
    



trains = []
for e in getVals():
    trains.append(Train(e.vehicle.position.latitude, e.vehicle.position.longitude, e.vehicle.trip.trip_id, e.vehicle.trip.route_id))
    
for t in trains:
    
    t.getStation()
    print(t)
