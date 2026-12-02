########### Python 3.2 #############
import urllib.request, json
from google.transit import gtfs_realtime_pb2

try:
    url = "https://api.wmata.com/gtfs/rail-gtfsrt-vehiclepositions.pb"

    hdr ={
    # Request headers
    'Cache-Control': 'no-cache',
    'api_key': 'e13626d03d8e4c03ac07f95541b3091b',
    }

    req = urllib.request.Request(url, headers=hdr)
    feed = gtfs_realtime_pb2.FeedMessage()
    req.get_method = lambda: 'GET'
    response = urllib.request.urlopen(req)
    feed.ParseFromString(response.content)
    for entity in feed.entity:
        if entity.HasField('trip_update'):
            print(entity.trip_update)
except Exception as e:
    print(e)
####################################