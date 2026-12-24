class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleetCount = 1
        fleetTime = 0
        for i in range(len(cars) - 1):
            currTime = (target - cars[i][0])/cars[i][1]
            if fleetTime < currTime or i == 0:
                fleetTime = currTime
            nextTime = (target - cars[i+1][0])/cars[i+1][1]
            if nextTime > fleetTime:
                fleetCount += 1
                fleetTime = nextTime
        return fleetCount