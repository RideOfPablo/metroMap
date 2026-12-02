########### Python 3.2 #############
from google.transit import gtfs_realtime_pb2
import requests
from PIL import Image

GRID_POS_RED = {
        "Glenmont": (34, 1),
        "Wheaton": (34, 4),
        "Forest Glen": (34, 8),
        "Silver Spring": (34, 12),
        "Takoma": (36, 14),
        "Fort Totten": (39, 17),
        "Brookland": (43, 21),
        "Rhode Island Av": (44, 22),
        "NoMa - Galla": (44, 26),
        "Union Station": (44, 29),
        "Judiciary Sq": (41, 31),
        "Gallery Place": (38, 31),
        "Metro Center": (32, 31),
        "CURVE_ADJ_1": (27, 30),
        "Farragut North": (26, 24),
        "Dupont Circle": (26, 22),
        "Woodley Park": (25, 21),
        "Cleveland Park": (24, 20),
        "Van Ness": (23, 19),
        "Tenlytown": (22, 18),
        "Friendship Heights": (21, 17),
        "Bethedsda": (20, 16),
        "Medical Center": (18, 14),
        "Grosvenor": (16, 12),
        "North Bethedsda": (14, 10),
        "Twinbrook": (12, 8),
        "Rockville": (10, 6),
        "Shady Grove": (8, 4)

    }
REAL_POS_RED = {
        "Glenmont": (39.061870,  -77.053711),
        "Wheaton": (39.038690,  -77.050274),
        "Forest Glen": (39.015448,  -77.042947),
        "Silver Spring": (38.993700,  -77.031206),
        "Takoma": ( 38.975509,  -77.017857),
        "Fort Totten": (38.951667,  -77.002136),
        "Brookland": (38.933247,  -76.994527),
        "Rhode Island Av": (38.920848,  -76.995962),
        "NoMa - Galla": (38.905787,  -77.003649),
        "Union Station": (38.897780,  -77.007099),
        "Judiciary Sq": (38.897216,  -77.017576),
        "Gallery Place": (38.898381,  -77.021748),
        "Metro Center": (38.898355, -77.028069),
        "CURVE_ADJ_1": (38.899046,  -77.035574),
        "Farragut North": (38.903133,  -77.039563),
        "Dupont Circle": (38.911032,  -77.044226),
        "Woodley Park": (38.924556,  -77.052086),
        "Cleveland Park": (38.936122,  -77.058803),
        "Van Ness": (38.944543,  -77.063647),
        "Tenlytown": (38.948062,  -77.079300),
        "Friendship Heights": (38.961058,  -77.085815),
        "Bethedsda": (38.984204,  -77.093985),
        "Medical Center": (38.999190,  -77.096825),
        "Grosvenor": (39.029080,  -77.103812),
        "North Bethedsda": (39.047607,  -77.112731),
        "Twinbrook": (39.062382,  -77.120912),
        "Rockville": (39.084218,  -77.146242),
        "Shady Grove": (39.119964,  -77.164687)
    }
LINE_SEGMENTS_RED = [
    ("Glenmont", "Wheaton"),
    ("Wheaton", "Forest Glen"),
    ("Forest Glen", "Silver Spring"),
    ("Silver Spring", "Takoma"),
    ("Takoma", "Fort Totten"),
    ("Fort Totten", "Brookland"),
    ("Brookland", "Rhode Island Av"),
    ("Rhode Island Av", "NoMa - Galla"),
    ("NoMa - Galla", "Union Station"),
    ("Union Station", "Judiciary Sq"),
    ("Judiciary Sq", "Gallery Place"),
    ("Gallery Place", "Metro Center"),
    ("Metro Center", "CURVE_ADJ_1"),
    ("CURVE_ADJ_1", "Farragut North"),
    ("Farragut North", "Dupont Circle"),
    ("Dupont Circle", "Woodley Park"),
    ("Woodley Park", "Cleveland Park"),
    ("Cleveland Park", "Van Ness"),
    ("Van Ness", "Tenlytown"),
    ("Tenlytown", "Friendship Heights"),
    ("Friendship Heights", "Bethedsda"),
    ("Bethedsda", "Medical Center"),
    ("Medical Center", "Grosvenor"),
    ("Grosvenor", "North Bethedsda"),
    ("North Bethedsda", "Twinbrook"),
    ("Twinbrook", "Rockville"),
    ("Rockville", "Shady Grove")
]
import math

def point_to_segment_distance(P, A, B):
    """Returns (distance, t) where t is the projection factor along AB."""
    #print("P: ", P)
    #print("A: ", A)
    #print("B: ", B)
    Px, Py = P
    Ax, Ay = A
    Bx, By = B

    # Vector AB
    ABx = Bx - Ax
    ABy = By - Ay

    # Vector AP
    APx = Px - Ax
    APy = Py - Ay

    # Squared length of AB
    AB_len2 = ABx * ABx + ABy * ABy
    if AB_len2 == 0:
        # A and B are the same point
        dist = math.hypot(Px - Ax, Py - Ay)
        return dist, 0.0

    # Projection scalar t (where proj = A + t * AB)
    t = (APx * ABx + APy * ABy) / AB_len2

    # Clamp t to segment [0, 1]
    if t < 0:
        t = 0.0
    elif t > 1:
        t = 1.0

    # Projection point
    projx = Ax + t * ABx
    projy = Ay + t * ABy

    # Distance from P to projected point
    dist = math.hypot(Px - projx, Py - projy)

    return dist, t




def find_nearest_segment(train_pos):
    best_dist = float("inf")
    best_segment = None
    best_t = None

    for A_name, B_name in LINE_SEGMENTS_RED:
        #print("A_name: ",A_name)
        #print("B_name: ",B_name)
        A = REAL_POS_RED[A_name]
        B = REAL_POS_RED[B_name]
        #print("A: ",A)
        #print("B: ",B)
        #print("train_pos: ",train_pos)

        dist, t = point_to_segment_distance(train_pos, A, B)

        if dist < best_dist:
            best_dist = dist
            best_segment = (A_name, B_name)
            best_t = t

    return best_segment, best_t


def train_grid_position(train_lat, train_lon):
    train_pos = (train_lat, train_lon)
    #print("train_pos: ", train_pos)
    # 1. Find closest track segment & interpolation factor
    (A_name, B_name), t = find_nearest_segment(train_pos)

    # 2. Get station grid coords
    Ax, Ay = GRID_POS_RED[A_name]
    Bx, By = GRID_POS_RED[B_name]

    # 3. Interpolate between them using t
    gx = Ax + t * (Bx - Ax)
    gy = Ay + t * (By - Ay)

    return int(round(gx)), int(round(gy))
#print(train_grid_position(38.960872650146484, -77.08576202392578))


def in_bbox(x, y, cx, cy, half_width, half_height):
    return abs(x - cx) <= half_width and abs(y - cy) <= half_height

def gps_to_grid(lat, lon):
    """
    Convert a GPS coordinate (lat, lon) into a grid coordinate on a 64x64 grid.

    :return: (x, y) grid coordinates as integers
    """
    grid_size=64
    # Normalize longitude -> x
    x = (lon - -77.493944) / (-76.844777 - -77.493944) * (grid_size - 1)
    # Normalize latitude -> y (invert because image coords go downward)
    y = (39.117809 - lat) / (39.117809 - 38.766184) * (grid_size - 1)

    # Clip and convert to int
    x = int(max(0, min(grid_size - 1, x)))
    y = int(max(0, min(grid_size - 1, y)))

    return [x, y]

def getVals():
    feed = gtfs_realtime_pb2.FeedMessage()
    hdr ={
        # Request headers
        'Cache-Control': 'no-cache',
        'api_key': 'e13626d03d8e4c03ac07f95541b3091b',
        }
    response = requests.get('https://api.wmata.com/gtfs/rail-gtfsrt-vehiclepositions.pb', headers=hdr)

    feed.ParseFromString(response.content)
    data = []
    x_vals = []
    y_vals = []
    for entity in feed.entity:
        #print(entity)
        #if (entity.vehicle.trip.route_id in ["RED", "BLUE", "YELLOW", "ORANGE", "SILVER", "GREEN"]):
        # only show red line trains for better mappings :)
        
        if (entity.vehicle.trip.route_id == "RED"):
            #print(entity)
            x_vals.append(entity.vehicle.position.latitude)
            y_vals.append(entity.vehicle.position.longitude)
        
    #print(red_mappings)
    #train_grid_position(lat, long)
    #print(data)
    gridxli = []
    gridyli = []
    for i in range(len(x_vals)):
        #print(element)
        #print("GPS Data: ",x_vals[i], y_vals[i])
        #train_grid_position(38.960872650146484, -77.08576202392578)
        gridx, gridy = train_grid_position(x_vals[i], y_vals[i])
        #print("Converted from GPS: ",gridx,gridy)
        gridxli.append(gridx)
        gridyli.append(gridy)

        """
        assigned = False
        for e in red_mappings:
            if in_bbox(gps_to_grid(element[0], element[1])[0], gps_to_grid(element[0], element[1])[1]):
                assigned = True
                x_vals.append(e["remap"][0])
                y_vals.append(e["remap"][1])
                mapped_trak.append(e["remap"])
        if not assigned:
            x_vals.append(gps_to_grid(element[0], element[1])[0])
            y_vals.append(gps_to_grid(element[0], element[1], -10, 0, 1.5)[1])
        """

    return gridxli, gridyli

    
#getVals()

####################################




