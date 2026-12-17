"""Starter code for the kitchen order scheduling interview."""

chef_times = {
    # Chef A takes 20 seconds to chop, Chef B takes 30, and Chef C takes 40.
    "Chop": [20, 30, 40],
    "Grill": [60, 40, 70],
    "Fry": [50, 60, 30],
    "Plate": [10, 20, 20],
}

# In each recipe, the position gives the step order and the value names the station.
order = [
    ["Chop", "Grill", "Plate"],  # Burger
    ["Chop", "Fry", "Plate"],  # Fries
    ["Chop", "Grill", "Fry", "Plate"],  # Chicken
]


def minimum_completion_time(
    order: list[list[str]],
    chef_times: dict[str, list[int]],
) -> int:
    """Return the minimum time in seconds to finish all dishes.

    Each recipe lists its stations in preparation order. The station
    durations are listed in Chef A, Chef B, Chef C order. Each chef
    handles one step at a time, and chefs can share a station.
    """
    next_steps = [0] * len(order)
    dish_finish_times = [0] * len(order)
    chef_finish_times = [0, 0, 0]

    # A feasible schedule runs all steps sequentially, using the fastest
    # chef for each step.
    best_time = sum(min(chef_times[station]) for recipe in order for station in recipe)

    def search(steps_remaining: int, latest_finish: int) -> None:
        nonlocal best_time

        # Adding steps cannot reduce the latest finish in this branch.
        if latest_finish >= best_time:
            return
        if steps_remaining == 0:
            best_time = latest_finish
            return

        for dish, recipe in enumerate(order):
            step = next_steps[dish]
            if step == len(recipe):
                continue

            previous_dish_finish = dish_finish_times[dish]
            next_steps[dish] += 1
            for chef, duration in enumerate(chef_times[recipe[step]]):
                previous_chef_finish = chef_finish_times[chef]
                finish = max(previous_dish_finish, previous_chef_finish) + duration
                dish_finish_times[dish] = finish
                chef_finish_times[chef] = finish

                search(steps_remaining - 1, max(latest_finish, finish))

                chef_finish_times[chef] = previous_chef_finish

            next_steps[dish] = step
            dish_finish_times[dish] = previous_dish_finish

    search(sum(map(len, order)), 0)
    return best_time
