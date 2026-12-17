from pprint import pprint

sample_dishes = {
    "vegetable_stir_fry": ["chop", "saute", "plate"],
    "grilled_vegetables": ["chop", "grill", "plate"],
    "rice_noodle_stir_fry": ["soak", "saute", "plate"],
}

sample_chef_times = {
    "chef_1": {"chop": 3, "soak": 10, "saute": 8, "grill": 12, "plate": 2},
    "chef_2": {"chop": 5, "soak": 10, "saute": 5, "grill": 10, "plate": 3},
    "chef_3": {"chop": 4, "soak": 10, "saute": 7, "grill": 8, "plate": 1},
}


def _print_state(state):
    pprint(state, sort_dicts=False)


def _check_completion(dishes, state, best) -> bool:
    all_steps_scheduled = all(
        state["next_step"][dish_name] == len(step_list)
        for dish_name, step_list in dishes.items()
    )

    if not all_steps_scheduled:
        return False

    total_time = max(state["dish_available"].values(), default=0)

    if total_time < best["total_time"]:
        best["total_time"] = total_time
        best["schedule"] = state["schedule"].copy()

    return True


def _backtrack_state(
    state,
    dish_name,
    dish_completion_index,
    previous_dish_available,
    chef,
    available_at,
):
    state["schedule"].pop()
    state["next_step"][dish_name] = dish_completion_index
    state["dish_available"][dish_name] = previous_dish_available
    state["chef_available"][chef] = available_at


def _search_schedule(dishes, chef_times, state, best):
    #_print_state(state)

    if _check_completion(dishes, state, best):
        return

    # go through the keys and values in the dishes
    # dish name - list of dish steps
    for dish_name, step_list in dishes.items():
        dish_completion_index = state["next_step"][dish_name]

        if dish_completion_index >= len(step_list):
            continue  # All steps for this dish are already scheduled.

        step_to_assign = step_list[dish_completion_index]

        for chef, available_at in state["chef_available"].items():
            # print(dish_name, dish_completion_index, step_to_assign, chef)
            duration = chef_times[chef][step_to_assign]

            start_time = max(available_at, state["dish_available"][dish_name])
            finish_time = start_time + duration

            # this is crucial, don't go further into recursion, if you have already exceeded
            # the existing best time. This is a major time improvement.
            if finish_time >= best["total_time"]:
                continue

            # Save the dish's previous ready time for backtracking.
            previous_dish_available = state["dish_available"][dish_name]

            state["schedule"].append({
                "dish": dish_name,
                "step_index": dish_completion_index,
                "step": step_to_assign,
                "chef": chef,
                "start": start_time,
                "end": finish_time,
            })

            state["next_step"][dish_name] += 1
            state["dish_available"][dish_name] = finish_time
            state["chef_available"][chef] = finish_time

            # Explore the remaining steps with this assignment in place.
            _search_schedule(dishes, chef_times, state, best)

            # Restore the previous state before trying the next candidate.
            _backtrack_state(
                state,
                dish_name,
                dish_completion_index,
                previous_dish_available,
                chef,
                available_at,
            )


def schedule_order(dishes, chef_times):
    state = {
        # Steps scheduled so far, with their assigned chef and start/end times.
        "schedule": [],

        # Index of the next recipe step to schedule for each dish.
        # for every key in dishes, initialize to 0
        "next_step": {dish: 0 for dish in dishes},

        # Earliest time each dish can start its next step.
        # same as above: for every key in dishes, initialize to 0
        "dish_available": {dish: 0 for dish in dishes},

        # Earliest time each chef can take another step.
        # for every key in chef, initialize to 0
        "chef_available": {chef: 0 for chef in chef_times},


    }

    best = {"schedule": None, "total_time": float("inf")}
    _search_schedule(dishes, chef_times, state, best)
    return best


if __name__ == "__main__":
    best = schedule_order(sample_dishes, sample_chef_times)
    pprint(best, sort_dicts=False)
