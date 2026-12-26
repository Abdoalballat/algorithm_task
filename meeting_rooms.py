def count_meeting_rooms(schedule):
    if len(schedule) == 0:
        return 0

    start_times = sorted(item[0] for item in schedule)
    end_times = sorted(item[1] for item in schedule)

    rooms_in_use = 0
    end_idx = 0

    for current_start in start_times:
        if current_start < end_times[end_idx]:
            rooms_in_use += 1
        else:
            end_idx += 1

    return rooms_in_use


if __name__ == "__main__":
    sessions = [[0, 30], [5, 10], [15, 20]]
    print(count_meeting_rooms(sessions))