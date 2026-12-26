from math import ceil

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # dist = [target - i for i in position]
        # step = [int(i / j) for i, j in zip(dist, speed)]
        # res = len(set(step))
        # print(dist)
        # print(step)
        # return res

        fleet_cnt = 0
        max_arrival_time = 0
        arrival_time = [(target - i) / j for i, j in zip(position, speed)]
        cars = list(zip(position, arrival_time))
        cars.sort(key=lambda x: x[0], reverse=True)
        # print(cars)
        for pos, t in cars:
            if t > max_arrival_time:
                fleet_cnt += 1
                max_arrival_time = t
        return fleet_cnt