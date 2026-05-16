from math import inf
import heapq

# ----------------------------
# 1) Map every gate to a node
# ----------------------------
gate_to_node = {
    # A
    "A1": "A_G1_8", "A2": "A_G1_8", "A3": "A_G1_8", "A4": "A_G1_8",
    "A5": "A_G1_8", "A6": "A_G1_8", "A7": "A_G1_8", "A8": "A_G1_8",
    "A9": "A_G9_10", "A10": "A_G9_10",
    "A11": "A_G11_12", "A12": "A_G11_12",
    "A13": "A_G13_14", "A14": "A_G13_14",
    "A15": "A15",
    "A16": "A_G16_20", "A17": "A_G16_20", "A18": "A_G16_20",
    "A19": "A_G16_20", "A20": "A_G16_20",
    "A21": "A21",

    # B
    "B1": "B_G1_4", "B2": "B_G1_4", "B3": "B_G1_4", "B4": "B_G1_4",
    "B5": "B5", "B6": "B6", "B7": "B7", "B8": "B8", "B9": "B9", "B10": "B10",

    # C
    "C1": "C_G1_3", "C2": "C_G1_3", "C3": "C_G1_3",
    "C11": "C_G11_12", "C12": "C_G11_12",
    "C13": "C_G13_14", "C14": "C_G13_14",
    "C15": "C15", "C16": "C16", "C17": "C17", "C18": "C18",
    "C19": "C_G19_25_26", "C25": "C_G19_25_26", "C26": "C_G19_25_26",
    "C20": "C_G20_21", "C21": "C_G20_21",
    "C22": "C22", "C23": "C23", "C24": "C24",

    # D (top-row labels partly unreadable in the PNG, so positional IDs used)
    "D30": "D30",
    "D31": "D_G31_32", "D32": "D_G31_32",
    "D33": "D_G33_34", "D34": "D_G33_34",
    "D35": "D35",
    "D36": "D36",
    "D37": "D37",
    "D38": "D_G38_48_49", "D48": "D_G38_48_49", "D49": "D_G38_48_49",
    "D40": "D40",
    "D41": "D41",
    "D42": "D_G42_43", "D43": "D_G42_43",
    "D44": "D_G44_45", "D45": "D_G44_45",
    "D46": "D46",
    "D47": "D47",

    # E
    "E1": "E1", "E2": "E2", "E3": "E3", "E4": "E4", "E5": "E5",
    "E6": "E6", "E7": "E_G7_8_12", "E8": "E_G7_8_12", "E12": "E_G7_8_12",
    "E10": "E10", "E11": "E11",
    "E20": "E20",
    "E22": "E_G22_23", "E23": "E_G22_23",
    "E24": "E_G24_25", "E25": "E_G24_25",
    "E26": "E26",
    "E27": "E27",
    "E28": "E28",
    

    # F
    "F31": "F31", "F32": "F32", "F33": "F33", "F34": "F34",
    "F35": "F35", "F36": "F36", "F37": "F37", "F39": "F39",
    "F40": "F40", "F41": "F41", "F42": "F42",
    "F50": "F50",
    "F51": "F_G51_52", "F52": "F_G51_52",
    "F53": "F_G53_54", "F54": "F_G53_54",
    "F55": "F_G55_56", "F56": "F_G55_56",
    "F57": "F_G57_58", "F58": "F_G57_58",
    "F59": "F_G59_60", "F60": "F_G59_60",

     # Piers / main connector nodes
    "A_PIER": "A_PIER",
    "B_PIER": "B_PIER",
    "C_PIER": "C_PIER",
    "D_PIER": "D_PIER",
    "E_PIER": "E_PIER",
    "F_PIER": "F_PIER",
}

# -------------------------------------------
# 2) Direct edges only (times in SECONDS)
# -------------------------------------------
edges = [
    # A zone
    ("A_G16_20", "A15", 60),
    ("A15", "A21", 30),
    ("A15", "A_G13_14", 60),
    ("A21", "A_G13_14", 60),
    ("A_G13_14", "A_G11_12", 60),
    ("A_G11_12", "A_G9_10", 60),
    ("A_G9_10", "A_PIER", 90),
    ("A_G1_8", "A_PIER", 30),

    # A -> B link
    ("A_PIER", "B_PIER", 360),

    # B zone
    ("B_G1_4", "B_PIER", 30),
    ("B_PIER", "B5", 90),
    ("B5", "B6", 30),
    ("B6", "B7", 60),
    ("B7", "B8", 60),
    ("B8", "B9", 60),
    ("B9", "B10", 60),
    ("B10", "C_G1_3", 60),

    # C zone
    ("C_G1_3", "C_PIER", 30),
    ("C_G1_3", "C_G20_21", 150),
    ("C_G20_21", "C22", 60),
    ("C_G20_21", "C_G11_12", 30),
    ("C22", "C23", 60),
    ("C22", "C_G13_14", 30),
    ("C23", "C24", 150),
    ("C23", "C15", 30),
    ("C_PIER", "C_G11_12", 120),
    ("C_G11_12", "C_G13_14", 60),
    ("C_G13_14", "C15", 30),
    ("C15", "C16", 30),
    ("C16", "C17", 90),
    ("C17", "C18", 60),
    ("C18", "C24", 30),
    ("C18", "C_G19_25_26", 60),
    ("C24", "C_G19_25_26", 60),

    # C -> D link
    ("C_PIER", "D_PIER", 360),   # top D branch root; printed label unclear

    # D zone
    ("D_PIER", "D30", 30),
    ("D30", "D_G31_32", 60),
    ("D_G31_32", "D_G33_34", 60),
    ("D_G33_34", "D35", 60),
    ("D40", "D41", 60),
    ("D41", "D_G42_43", 90),
    ("D_G42_43", "D_G44_45", 60),
    ("D_G44_45", "D46", 60),
    ("D_PIER", "D41", 30),
    ("D30", "D_G42_43", 30),
    ("D_G31_32", "D_G44_45", 30),
    ("D_G33_34", "D46", 30),
    ("D35", "D36", 60),
    ("D36", "D37", 60),
    ("D37", "D_G38_48_49", 60),
    ("D46", "D47", 120),
    ("D47", "D_G38_48_49", 60),
    ("D40", "E28", 90),

    # E zone
    ("E_PIER", "E20", 120),
    ("E20", "E_G22_23", 90),
    ("E_G22_23", "E_G24_25", 90),
    ("E_G24_25", "E26", 90),
    ("E26", "E27", 90),
    ("E27", "E28", 90),
    ("E_PIER", "E1", 30),
    ("E1", "E2", 30),
    ("E2", "E3", 60),
    ("E3", "E4", 60),
    ("E4", "E5", 90),
    ("E5", "E10", 90),
    ("E10", "E11", 60),
    ("E11", "E_G7_8_12", 90),
    ("E5", "E6", 90),
    ("E6", "E10", 30),
    ("E6", "E_G7_8_12", 150),

    # F zone
    ("F_G59_60", "F_G57_58", 30),
    ("F_G57_58", "F_G55_56", 30),
    ("F_G55_56", "F_G53_54", 30),
    ("F_G53_54", "F_G51_52", 30),
    ("F_G51_52", "F50", 30),
    ("F50", "F_PIER", 30),
    ("F_PIER", "F31", 30),
    ("F31", "F32", 60),
    ("F32", "F33", 60),
    ("F33", "F34", 90),
    ("F34", "F40", 30),
    ("F34", "F35", 90),
    ("F40", "F41", 90),
    ("F41", "F35", 30),
    ("F41", "F42", 90),
    ("F35", "F36", 90),
    ("F42", "F36", 30),
    ("F42", "F37", 30),
    ("F36", "F37", 30),

    # E <-> F pier connector
    ("F_PIER", "E_PIER", 240),  # 4 min
]

# ----------------------------------------------------
# 3) Build graph + adjacency matrix from the edge list
# ----------------------------------------------------
all_nodes = sorted(set([u for u, _, _ in edges] + [v for _, v, _ in edges]))
node_idx = {node: i for i, node in enumerate(all_nodes)}

adj_matrix = [[inf] * len(all_nodes) for _ in all_nodes]
graph = {node: [] for node in all_nodes}

for i, node in enumerate(all_nodes):
    adj_matrix[i][i] = 0

for u, v, w in edges:
    ui = node_idx[u]
    vi = node_idx[v]
    adj_matrix[ui][vi] = w
    adj_matrix[vi][ui] = w
    graph[u].append((v, w))
    graph[v].append((u, w))

# ----------------------------------------------------
# 4) Shortest path
# ----------------------------------------------------
def shortest_time_between_nodes(start_node: str, end_node: str):
    pq = [(0, start_node)]
    dist = {node: inf for node in graph}
    prev = {node: None for node in graph}
    dist[start_node] = 0

    while pq:
        cur_dist, u = heapq.heappop(pq)
        if u == end_node:
            break
        if cur_dist > dist[u]:
            continue
        for v, w in graph[u]:
            nd = cur_dist + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    path = []
    cur = end_node
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    return dist[end_node], path

def shortest_time_between_gates(start_gate: str, end_gate: str):
    start_node = gate_to_node[start_gate]
    end_node = gate_to_node[end_gate]
    return shortest_time_between_nodes(start_node, end_node)

# Example
def format_time(seconds):
    mins = seconds // 60
    secs = seconds % 60
    if mins == 0:
        return f"{secs} sec"
    return f"{mins} min {secs} sec"

if __name__ == "__main__":
    while True:
        start = input("Start gate (or 'q' to quit): ").strip()
        if start.lower() == "q":
            break

        end = input("End gate: ").strip()

        try:
            seconds, path = shortest_time_between_gates(start, end)
            print(f"\nEstimated travel time: {format_time(seconds)}")
            print("Path:", " -> ".join(path), "\n")
        except Exception as e:
            print(f"\nError: {e}\n")