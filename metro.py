from collections import defaultdict
import heapq

STEP_MINUTES = 2
SWITCH_MINUTES = 5


def parse_line(raw_names):
    return [name.strip() for name in raw_names.split(",")]


SHARED_L3 = parse_line(
    "Adly Mansour, El Haykestep, Omar Ibn El Khattab, Qubaa, Hesham Barakat, "
    "El Nozha, Nadi El Shams, Alf Maskan, Heliopolis, Haroun, Al Ahram, "
    "Koleyet El Banat, Stadium, Fair Zone, Abbassia, Abdou Pasha, El Geish, "
    "Bab El Shaaria, Attaba, Nasser, Maspero, Safaa Hegazy, Kit Kat"
)

METRO_LINES = {
    "1": parse_line(
        "Helwan, Ain Helwan, Helwan University, Wadi Hof, Hadayek Helwan, El Maasara, "
        "Tora El Asmant, Kozzika, Tora El Balad, Thakanat El Maadi, Maadi, Hadayek El Maadi, "
        "Dar El Salam, El Zahraa, Mar Girgis, El Malek El Saleh, Sayeda Zeinab, Saad Zaghloul, "
        "Sadat, Nasser, Orabi, Al Shohadaa, Ghamra, El Demerdash, Manshiet El Sadr, "
        "Kobri El Qobba, Hammamat El Qobba, Saray El Qobba, Hadayek El Zaitoun, "
        "Helmeyet El Zaitoun, El Matareyya, Ain Shams, Ezbet El Nakhl, El Marg, New El Marg"
    ),
    "2": parse_line(
        "Shubra El Kheima, Koliet El Zeraa, Mezallat, Khalafawy, St Teresa, Rod El Farag, "
        "Massara, Al Shohadaa, Attaba, Mohamed Naguib, Sadat, Opera, Dokki, El Bohooth, "
        "Cairo University, Faisal, Giza, Omm El Misryeen, Sakiat Mekki, El Mounib"
    ),
    "3A": SHARED_L3 + parse_line("Sudan, Imbaba, El Bohy, El Qawmia, Ring Road, Rod El Farag Axis"),
    "3B": SHARED_L3 + parse_line("Tawfikia, Wadi El Nil, Gamat El Dowal, Boulak El Dakrour, Cairo University"),
}


def create_network():
    adjacency = defaultdict(list)
    station_to_lines = defaultdict(list)

    for line_id, stops in METRO_LINES.items():
        for idx, stop in enumerate(stops):
            node = (stop, line_id)
            station_to_lines[stop].append(line_id)
            if idx + 1 < len(stops):
                next_node = (stops[idx + 1], line_id)
                adjacency[node].append((next_node, STEP_MINUTES, 1))
                adjacency[next_node].append((node, STEP_MINUTES, 1))

    for stop, lines in station_to_lines.items():
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                a = (stop, lines[i])
                b = (stop, lines[j])
                adjacency[a].append((b, SWITCH_MINUTES, 0))
                adjacency[b].append((a, SWITCH_MINUTES, 0))

    return adjacency, set(station_to_lines.keys())


NETWORK, ALL_STATIONS = create_network()


def shortest_trip(origin, destination, priority="time"):
    if origin not in ALL_STATIONS or destination not in ALL_STATIONS:
        raise ValueError("محطة غير موجودة")

    pq = []
    best_cost = {}
    parent = {}

    for node in NETWORK:
        if node[0] == origin:
            initial = (0, 0)
            best_cost[node] = initial
            parent[node] = None
            heapq.heappush(pq, (initial, node))

    target_node = None

    while pq:
        cost, current = heapq.heappop(pq)
        if cost != best_cost.get(current):
            continue

        if current[0] == destination:
            target_node = current
            break

        for neighbor, mins, stop_inc in NETWORK[current]:
            cur_primary, cur_secondary = cost
            if priority == "time":
                new_cost = (cur_primary + mins, cur_secondary + stop_inc)
            else:
                new_cost = (cur_primary + stop_inc, cur_primary + mins)

            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(pq, (new_cost, neighbor))

    route = []
    node = target_node
    while node is not None:
        route.append(node)
        node = parent[node]
    route.reverse()

    p1, p2 = best_cost[target_node]
    total_minutes, total_stops = (p1, p2) if priority == "time" else (p2, p1)
    return {"minutes": total_minutes, "stations": total_stops, "path": route}


def display_trip(info):
    steps = info["path"]
    previous_station = None

    for stop, line_id in steps:
        if previous_station == stop:
            print(f"  -> تحويل إلى الخط {line_id}")
        else:
            print(f"- {stop} [خط {line_id}]")
        previous_station = stop

    print(f"\nإجمالي المحطات: {info['stations']} | الزمن المقدر: {info['minutes']} دقيقة")


if __name__ == "__main__":
    src = input("From: ").strip()
    dst = input("To: ").strip()
    pref = input("Mode (time/stations): ").strip() or "time"
    try:
        display_trip(shortest_trip(src, dst, pref))
    except ValueError as err:
        print(err)