import csv
import math
import matplotlib.pyplot as plt

# Исходные данные экспериментов виртуального стенда efizika.ru (Работа № 224)
# Формат: (№, Газ, M [кг/моль], m [кг], P0 [кПа], V0 [м^3], t0 [°C], Pi [кПа], Vi [м^3], ti [°C])
experiments = [
    (1, "Воздух", 0.029, 0.010, 100.0, 0.00840, 20, 210.0, 0.00400, 20),
    (2, "Кислород", 0.032, 0.012, 110.0, 0.00845, 20, 186.0, 0.00500, 20),
    (3, "Азот", 0.028, 0.010, 105.0, 0.00845, 25, 177.5, 0.00500, 25),
    (4, "Аргон", 0.040, 0.015, 115.0, 0.00807, 20, 206.0, 0.00450, 20),
    (5, "Углекислый газ", 0.044, 0.016, 108.0, 0.00820, 22, 197.0, 0.00450, 22),
]

results = []
print(f"{'№':<3} {'Газ':<15} {'P0*V0':<10} {'Pi*Vi':<10} {'Δ(PV)':<10} {'ε(PV), %':<10}")
print("-" * 62)

for num, gas, M, m, P0, V0, t0, Pi, Vi, ti in experiments:
    T0 = t0 + 273.15
    Ti = ti + 273.15
    p0v0 = P0 * V0
    pivi = Pi * Vi
    abs_err = abs(pivi - p0v0)
    rel_err = (abs_err / p0v0) * 100
    results.append([num, gas, M, m, P0, V0, t0, round(T0, 2), Pi, Vi, ti, round(Ti, 2),
                    round(p0v0, 4), round(pivi, 4), round(abs_err, 4), round(rel_err, 2)])
    print(f"{num:<3} {gas:<15} {p0v0:<10.4f} {pivi:<10.4f} {abs_err:<10.4f} {rel_err:<10.2f}")

# Сохранение результатов в CSV
with open("results_lab_224.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["№", "Газ", "M (кг/моль)", "m (кг)", "P0 (кПа)", "V0 (м3)", "t0 (°C)", "T0 (К)",
                     "Pi (кПа)", "Vi (м3)", "ti (°C)", "Ti (К)", "P0*V0", "Pi*Vi", "Δ(PV)", "ε(PV), %"])
    writer.writerows(results)

# Построение графика изотермы P(V) для опыта №1 (Воздух, T = 293.15 K)
V_vals = [0.0035 + i * 0.0002 for i in range(30)]
const_pv = 100.0 * 0.00840  # P0 * V0 = 0.84 кПа*м^3
P_vals = [const_pv / v for v in V_vals]

plt.figure(figsize=(7, 4.5))
plt.plot(V_vals, P_vals, label="Теоретическая изотерма (T = 293.15 К)", color="#1f4e78", linewidth=2)
plt.scatter([0.00840, 0.00400], [100.0, 210.0], color="#d9534f", zorder=5, label="Экспериментальные точки (Воздух)")
plt.title("Изотермический процесс: зависимость давления P от объёма V")
plt.xlabel("Объём V, м³")
plt.ylabel("Давление P, кПа")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("isotherm_plot.png", dpi=150)
print("\nГрафик сохранён в isotherm_plot.png, таблица — в results_lab_224.csv")
