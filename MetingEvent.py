import random
import datetime
from enum import Enum


class MeasurementType(Enum):
    GELUID = 1
    FIJNSTOF = 2
    TEMPERATUUR = 3


class MetingEvent:
    def __init__(self):
        self.timestamp = datetime.datetime.now() + datetime.timedelta(minutes=-random.randint(0, 5))
        self.x = round(4.35 + random.uniform(0, 0.01), 7)
        self.y = round(51.18 + random.uniform(0, 0.01), 7)
        self.type = random.choice(list(MeasurementType))
        self.value = self.generate_value_based_on_location_and_type()

    def to_dict(self):
        return {
            'timestamp': str(self.timestamp.strftime("%Y-%m-%dT%H:%M:%SZ")),  # Specific format
            'x': self.x,
            'y': self.y,
            'type': self.type.name,
            'value': self.value
        }

    def generate_value_based_on_location_and_type(self):
        conditions = [
            # Quadrant 1
            [self.x < 4.355 and self.y < 51.185, MeasurementType.GELUID, 50.0, 10.0],
            [self.x < 4.355 and self.y < 51.185, MeasurementType.FIJNSTOF, 20.0, 5.0],
            [self.x < 4.355 and self.y < 51.185, MeasurementType.TEMPERATUUR, 15.0, 5.0],
            # Quadrant 2
            [self.x >= 4.355 and self.y < 51.185, MeasurementType.GELUID, 60.0, 10.0],
            [self.x >= 4.355 and self.y < 51.185, MeasurementType.FIJNSTOF, 25.0, 5.0],
            [self.x >= 4.355 and self.y < 51.185, MeasurementType.TEMPERATUUR, 20.0, 5.0],
            # Quadrant 3
            [self.x < 4.355 and self.y >= 51.185, MeasurementType.GELUID, 55.0, 10.0],
            [self.x < 4.355 and self.y >= 51.185, MeasurementType.FIJNSTOF, 22.0, 5.0],
            [self.x < 4.355 and self.y >= 51.185, MeasurementType.TEMPERATUUR, 18.0, 5.0],
            # Quadrant 4
            [self.x >= 4.355 and self.y >= 51.185, MeasurementType.GELUID, 65.0, 10.0],
            [self.x >= 4.355 and self.y >= 51.185, MeasurementType.FIJNSTOF, 30.0, 5.0],
            [self.x >= 4.355 and self.y >= 51.185, MeasurementType.TEMPERATUUR, 25.0, 5.0]
        ]

        for condition in conditions:
            if condition[0] and condition[1] == self.type:
                return condition[2] + random.random() * condition[3]

        raise Exception("No matching condition found")

    def __str__(self):
        return f"MetingEvent{{timestamp={self.timestamp}, x={self.x}, y={self.y}, type={self.type}, value={self.value}}}"
