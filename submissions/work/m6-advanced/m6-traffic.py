from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        members = list(Light)
        next_index = (members.index(self) + 1) % len(members)
        return members[next_index]

    @property
    def seconds(self):
        durations = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5,
        }
        return durations[self]


light = Light.RED
for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()
