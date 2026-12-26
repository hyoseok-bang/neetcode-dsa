class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # fleet_cnt = 0
        # max_arrival_time = 0
        # arrival_time = [(target - i) / j for i, j in zip(position, speed)]  # O(n)
        # cars = list(zip(position, arrival_time))  # O(n)
        # cars.sort(key=lambda x: x[0], reverse=True)  # O(nlogn)
        # for pos, t in cars:  # O(n)
        #     if t > max_arrival_time:
        #         fleet_cnt += 1
        #         max_arrival_time = t
        # return fleet_cnt

        fleet_cnt = 0
        max_arrival_time = 0
        cars = sorted(zip(position, speed), reverse=True)
        for pos, s in cars:
            t = (target - pos) / s
            if t > max_arrival_time:
                fleet_cnt += 1
                max_arrival_time = t
        return fleet_cnt