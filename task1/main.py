import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


# Функція для пошуку збільшуючого шляху (BFS)
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()

        for neighbor in range(len(capacity_matrix)):
            # Перевірка, чи є залишкова пропускна здатність у каналі
            if (
                not visited[neighbor]
                and capacity_matrix[current_node][neighbor]
                - flow_matrix[current_node][neighbor]
                > 0
            ):
                parent[neighbor] = current_node
                visited[neighbor] = True
                if neighbor == sink:
                    return True
                queue.append(neighbor)

    return False


# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, sink, nodes=None, verbose=False):
    num_nodes = len(capacity_matrix)
    flow_matrix = [
        [0] * num_nodes for _ in range(num_nodes)
    ]  # Ініціалізуємо матрицю потоку нулем
    parent = [-1] * num_nodes
    max_flow = 0
    iteration = 0

    # Поки є збільшуючий шлях, додаємо потік
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        iteration += 1

        # Знаходимо мінімальну пропускну здатність уздовж знайденого шляху (вузьке місце)
        path_flow = float("Inf")
        current_node = sink
        path = []

        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(
                path_flow,
                capacity_matrix[previous_node][current_node]
                - flow_matrix[previous_node][current_node],
            )
            path.append(current_node)
            current_node = previous_node
        path.append(source)
        path.reverse()

        if verbose and nodes:
            path_names = [nodes[i] for i in path]
            print(
                f"Ітерація {iteration}: {' -> '.join(path_names)}, потік: {path_flow}"
            )

        # Оновлюємо потік уздовж шляху, враховуючи зворотний потік
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        # Збільшуємо максимальний потік
        max_flow += path_flow

    return max_flow, flow_matrix


# Створюємо граф
G = nx.DiGraph()

# Додаємо ребра з пропускною здатністю
edges = [
    ("T1", "C1", 25),
    ("T1", "C2", 20),
    ("T1", "C3", 15),
    ("T2", "C3", 15),
    ("T2", "C4", 30),
    ("T2", "C2", 10),
    ("C1", "M1", 15),
    ("C1", "M2", 10),
    ("C1", "M3", 20),
    ("C2", "M4", 15),
    ("C2", "M5", 10),
    ("C2", "M6", 25),
    ("C3", "M7", 20),
    ("C3", "M8", 15),
    ("C3", "M9", 10),
    ("C4", "M10", 20),
    ("C4", "M11", 10),
    ("C4", "M12", 15),
    ("C4", "M13", 5),
    ("C4", "M14", 10),
]

# Додаємо всі ребра до графа
G.add_weighted_edges_from(edges)

# Позиції для малювання графа
pos = {
    "M14": (7, 0),
    "M13": (6, 0),
    "M12": (5, 0),
    "M11": (4, 0),
    "M10": (3, 0),
    "M9": (2, 0),
    "M8": (1, 0),
    "M7": (0, 0),
    "M1": (0, 4),
    "M2": (1, 4),
    "M3": (2, 4),
    "M4": (3, 4),
    "M5": (4, 4),
    "M6": (5, 4),
    "C1": (2, 3),
    "C2": (4, 3),
    "C3": (2, 1),
    "C4": (4, 1),
    "T1": (1, 2),
    "T2": (5, 2),
}


# Малюємо граф
plt.figure(figsize=(8, 5))
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2000,
    node_color="skyblue",
    font_size=10,
    font_weight="bold",
    arrows=True,
)
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)


print("=" * 80)
print("ЗАВДАННЯ: МАКСИМАЛЬНИЙ ПОТІК У ЛОГІСТИЧНІЙ МЕРЕЖІ")
print("Алгоритм: Едмондса-Карпа")
print("=" * 80)

# Створюємо відображення вершин на індекси
nodes = [
    "SOURCE",
    "T1",
    "T2",
    "C1",
    "C2",
    "C3",
    "C4",
    "M1",
    "M2",
    "M3",
    "M4",
    "M5",
    "M6",
    "M7",
    "M8",
    "M9",
    "M10",
    "M11",
    "M12",
    "M13",
    "M14",
    "SINK",
]

node_index = {node: i for i, node in enumerate(nodes)}
num_nodes = len(nodes)

# Ініціалізуємо матрицю пропускної здатності
capacity_matrix = [[0] * num_nodes for _ in range(num_nodes)]

# SOURCE -> Термінали (необмежена пропускна здатність)
capacity_matrix[node_index["SOURCE"]][node_index["T1"]] = 1000
capacity_matrix[node_index["SOURCE"]][node_index["T2"]] = 1000

# Термінал 1 -> Склади
capacity_matrix[node_index["T1"]][node_index["C1"]] = 25
capacity_matrix[node_index["T1"]][node_index["C2"]] = 20
capacity_matrix[node_index["T1"]][node_index["C3"]] = 15

# Термінал 2 -> Склади
capacity_matrix[node_index["T2"]][node_index["C2"]] = 10
capacity_matrix[node_index["T2"]][node_index["C3"]] = 15
capacity_matrix[node_index["T2"]][node_index["C4"]] = 30

# Склад 1 -> Магазини
capacity_matrix[node_index["C1"]][node_index["M1"]] = 15
capacity_matrix[node_index["C1"]][node_index["M2"]] = 10
capacity_matrix[node_index["C1"]][node_index["M3"]] = 20

# Склад 2 -> Магазини
capacity_matrix[node_index["C2"]][node_index["M4"]] = 15
capacity_matrix[node_index["C2"]][node_index["M5"]] = 10
capacity_matrix[node_index["C2"]][node_index["M6"]] = 25

# Склад 3 -> Магазини
capacity_matrix[node_index["C3"]][node_index["M7"]] = 20
capacity_matrix[node_index["C3"]][node_index["M8"]] = 15
capacity_matrix[node_index["C3"]][node_index["M9"]] = 10

# Склад 4 -> Магазини
capacity_matrix[node_index["C4"]][node_index["M10"]] = 20
capacity_matrix[node_index["C4"]][node_index["M11"]] = 10
capacity_matrix[node_index["C4"]][node_index["M12"]] = 15
capacity_matrix[node_index["C4"]][node_index["M13"]] = 5
capacity_matrix[node_index["C4"]][node_index["M14"]] = 10

# Магазини -> SINK (необмежена пропускна здатність)
for i in range(7, 21):  # M1 до M14
    capacity_matrix[i][node_index["SINK"]] = 1000

source = node_index["SOURCE"]
sink = node_index["SINK"]

# Виконуємо алгоритм Едмондса-Карпа
print("\nПОКРОКОВИЙ РОЗРАХУНОК:")
print("-" * 80)
max_flow, flow_matrix = edmonds_karp(capacity_matrix, source, sink, nodes, verbose=True)

print("\n" + "=" * 80)
print(f"МАКСИМАЛЬНИЙ ПОТІК: {max_flow} одиниць")
print("=" * 80)

# Аналіз потоків
print("\n1. АНАЛІЗ ПОТОКІВ ЧЕРЕЗ ТЕРМІНАЛИ:")
print("-" * 80)
terminal_flows = {}
for terminal in ["T1", "T2"]:
    t_idx = node_index[terminal]
    total = sum(
        flow_matrix[t_idx][node_index[w]]
        for w in ["C1", "C2", "C3", "C4"]
        if flow_matrix[t_idx][node_index[w]] > 0
    )
    terminal_flows[terminal] = total
    terminal_name = "Термінал 1" if terminal == "T1" else "Термінал 2"
    print(f"{terminal_name}: {total} одиниць")

print("\n2. АНАЛІЗ ПОТОКІВ ЧЕРЕЗ СКЛАДИ:")
print("-" * 80)
warehouse_flows = {}
for warehouse in ["C1", "C2", "C3", "C4"]:
    w_idx = node_index[warehouse]
    inflow = sum(flow_matrix[node_index[t]][w_idx] for t in ["T1", "T2"])
    outflow = sum(flow_matrix[w_idx][node_index[f"M{i}"]] for i in range(1, 15))
    warehouse_flows[warehouse] = (inflow, outflow)
    warehouse_name = f"Склад {warehouse[1]}"
    print(f"{warehouse_name}: Вхід={inflow}, Вихід={outflow}")

print("\n3. АНАЛІЗ ПОТОКІВ ДО МАГАЗИНІВ:")
print("-" * 80)
store_flows = {}
for i in range(1, 15):
    store = f"M{i}"
    s_idx = node_index[store]
    total = sum(flow_matrix[node_index[w]][s_idx] for w in ["C1", "C2", "C3", "C4"])
    store_flows[store] = total
    if total > 0:
        print(f"Магазин {i}: {total} одиниць")

# Таблиця розподілу потоків від терміналів до магазинів
print("\n" + "=" * 80)
print("ТАБЛИЦЯ: ФАКТИЧНИЙ ПОТІК ВІД ТЕРМІНАЛІВ ДО МАГАЗИНІВ")
print("=" * 80)
print(f"{'Термінал':<20} {'Магазин':<20} {'Фактичний Потік (одиниць)':<30}")
print("-" * 80)

terminal_to_store = {}
for terminal in ["T1", "T2"]:
    t_idx = node_index[terminal]
    terminal_name = "Термінал 1" if terminal == "T1" else "Термінал 2"

    for i in range(1, 15):
        store = f"M{i}"
        s_idx = node_index[store]

        # Обчислюємо потік через кожен склад
        flow_to_store = 0
        for warehouse in ["C1", "C2", "C3", "C4"]:
            w_idx = node_index[warehouse]
            t_to_w = flow_matrix[t_idx][w_idx]
            w_to_s = flow_matrix[w_idx][s_idx]

            if t_to_w > 0 and w_to_s > 0:
                # Пропорційний розподіл потоку
                w_total_out = sum(
                    flow_matrix[w_idx][node_index[f"M{j}"]] for j in range(1, 15)
                )
                if w_total_out > 0:
                    flow_to_store += (t_to_w * w_to_s) / w_total_out

        terminal_to_store[(terminal, store)] = flow_to_store
        if flow_to_store > 0:
            print(f"{terminal_name:<20} Магазин {i:<14} {flow_to_store:<30.2f}")

print("-" * 80)

# Відповіді на питання
print("\n" + "=" * 80)
print("ВІДПОВІДІ НА ПИТАННЯ")
print("=" * 80)

print("\n1. Які термінали забезпечують найбільший потік товарів до магазинів?")
print("-" * 80)
max_terminal = max(terminal_flows, key=terminal_flows.get)
terminal_name = "Термінал 1" if max_terminal == "T1" else "Термінал 2"
print(f"Відповідь: {terminal_name} забезпечує найбільший потік.")
print(
    f"  • Термінал 1: {terminal_flows['T1']} одиниць ({terminal_flows['T1']/max_flow*100:.1f}%)"
)
print(
    f"  • Термінал 2: {terminal_flows['T2']} одиниць ({terminal_flows['T2']/max_flow*100:.1f}%)"
)

print(
    "\n2. Які маршрути мають найменшу пропускну здатність і як це впливає на загальний потік?"
)
print("-" * 80)
bottlenecks = []
for i in range(num_nodes):
    for j in range(num_nodes):
        cap = capacity_matrix[i][j]
        flow = flow_matrix[i][j]
        if 0 < cap < 1000 and flow == cap:
            bottlenecks.append((nodes[i], nodes[j], cap))

print("Вузькі місця (ребра з повним використанням):")
for u, v, cap in sorted(bottlenecks, key=lambda x: x[2])[:10]:
    u_name = (
        u.replace("T1", "Термінал 1")
        .replace("T2", "Термінал 2")
        .replace("C", "Склад ")
        .replace("M", "Магазин ")
    )
    v_name = (
        v.replace("T1", "Термінал 1")
        .replace("T2", "Термінал 2")
        .replace("C", "Склад ")
        .replace("M", "Магазин ")
    )
    print(f"  • {u_name} → {v_name}: {cap} одиниць (100% використання)")

print("\nВплив: Ці маршрути обмежують загальний потік. Збільшення їх пропускної")
print("здатності призведе до збільшення максимального потоку в мережі.")

print("\n3. Які магазини отримали найменше товарів і чи можна збільшити їх постачання?")
print("-" * 80)
sorted_stores = sorted(store_flows.items(), key=lambda x: x[1])
print("Магазини з найменшим постачанням:")
for store, flow in sorted_stores[:5]:
    store_num = store[1:]
    print(f"  • Магазин {store_num}: {flow} одиниць")

print("\nМожливості збільшення постачання:")
for store, flow in sorted_stores[:3]:
    if flow == 0:
        store_num = store[1:]
        s_idx = node_index[store]
        print(f"\n  Магазин {store_num}:")
        for warehouse in ["C1", "C2", "C3", "C4"]:
            w_idx = node_index[warehouse]
            cap = capacity_matrix[w_idx][s_idx]
            if cap > 0:
                w_num = warehouse[1]
                print(
                    f"    - Доступна пропускна здатність через Склад {w_num}: {cap} одиниць"
                )
                print(f"      Потрібно збільшити потік до Складу {w_num}")

print("\n4. Чи є вузькі місця, які можна усунути для покращення ефективності?")
print("-" * 80)
print("РЕКОМЕНДАЦІЇ З ОПТИМІЗАЦІЇ:")
print("\nA. Критичні вузькі місця між терміналами та складами:")
for terminal in ["T1", "T2"]:
    t_idx = node_index[terminal]
    t_name = "Термінал 1" if terminal == "T1" else "Термінал 2"
    for warehouse in ["C1", "C2", "C3", "C4"]:
        w_idx = node_index[warehouse]
        cap = capacity_matrix[t_idx][w_idx]
        flow = flow_matrix[t_idx][w_idx]
        if cap > 0 and flow == cap:
            w_num = warehouse[1]
            print(
                f"  • {t_name} → Склад {w_num}: збільшити з {cap} до {int(cap*1.5)} одиниць"
            )

print("\nB. Загальні рекомендації:")
print("  • Пріоритезувати розширення маршрутів з 100% використанням")
print("  • Додати альтернативні маршрути для критичних напрямків")
print("  • Розглянути будівництво додаткового складу")
print("  • Впровадити систему динамічного перерозподілу товарів між складами")

print("\n" + "=" * 80)
print("ВИСНОВОК")
print("=" * 80)
print(f"Досягнуто максимального потоку: {max_flow} одиниць товару")
print("Це оптимальне значення згідно з теоремою про максимальний потік")
print("та мінімальний розріз для поточної конфігурації мережі.")
print("=" * 80)
# Відображаємо граф
plt.show()
