import re


def solution():
    with open("014.txt", "r") as f:
        reindeers = dict()

        for line in f:
            m = re.match(
                "(.*) can fly (\\d+) km/s for (\\d+) seconds, but then must rest for (\\d+) seconds.",
                line.strip(),
            )
            reindeers[m.group(1)] = tuple(
                map(int, (m.group(2), m.group(3), m.group(4)))
            )

    # First part can be solved by simulating the race to the end
    def first_part():
        seconds = 2503
        result = dict()

        for reindeer in reindeers:
            speed, stamina, pause = reindeers[reindeer]
            location = 0
            time = 0
            step = stamina + pause
            progress = speed * stamina
            # Step is stamina+pause, progress is speed*stamina
            while time + step < seconds:
                location += progress
                time += step

            # We are at the end of our last pause
            # We can still run a bit before reaching the target number of seconds
            # So we advance step by step until we hit the final value
            final_steps = min(stamina, seconds - time)
            location += final_steps * speed
            result[reindeer] = location

        return max(result.values())

    # Curious way to solve this is to create a generator for each reindeer
    def second_part():
        def simulate_reindeer(speed, stamina, pause):
            while True:
                for i in range(stamina):
                    yield speed
                for i in range(pause):
                    yield 0

        simulators = list()
        score = dict()
        location = dict()

        for reindeer in reindeers:
            score[reindeer] = 0
            location[reindeer] = 0
            speed, stamina, pause = reindeers[reindeer]
            simulators.append((reindeer, simulate_reindeer(speed, stamina, pause)))

        seconds = 2503

        for _ in range(seconds + 1):
            # Everyone moves forward
            for reindeer, simulator in simulators:
                location[reindeer] += next(simulator)

            # We get the location of whomever is ahead
            leader_position = max(location.values())

            # If we have multiple leaders, each get a point
            for k, v in location.items():
                if v == leader_position:
                    score[k] += 1

        return max(score.values())

    return second_part()


if __name__ == "__main__":
    print(solution())
