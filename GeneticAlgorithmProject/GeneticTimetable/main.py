from genetic_algorithm import evolve, calculate_fitness, explain_fitness
from data import professors
import matplotlib.pyplot as plt

def get_professor_name(professor_id):
    for professor in professors:
        if professor.id == professor_id:
            return professor.name
    return "Nepoznat profesor"


best_schedule, fitness_history = evolve(
    population_size=50,
    generations=100,
    mutation_rate=0.2
)

print("Najbolji pronađeni raspored:")
print("Fitness:", calculate_fitness(best_schedule))
print()

for session in best_schedule:
    professor_name = get_professor_name(session.course.professor_id)

    print(
        session.course.name,
        "|",
        professor_name,
        "|",
        session.course.group,
        "|",
        session.room.name,
        "|",
        session.timeslot.day,
        session.timeslot.time
    )

with open("results/best_schedule.txt", "w", encoding="utf-8") as file:
    file.write(f"Fitness: {calculate_fitness(best_schedule)}\n\n")

    for session in best_schedule:
        professor_name = get_professor_name(
            session.course.professor_id
        )

        line = (
            f"{session.course.name} | "
            f"{professor_name} | "
            f"{session.course.group} | "
            f"{session.room.name} | "
            f"{session.timeslot.day} | "
            f"{session.timeslot.time}\n"
        )

        file.write(line)

print("\nRaspored sačuvan u results/best_schedule.txt")

with open("results/fitness_history.txt", "w", encoding="utf-8") as file:
    for index, fitness in enumerate(fitness_history, start=1):
        file.write(f"Generacija {index}: {fitness}\n")

print("Fitness istorija sačuvana u results/fitness_history.txt")

problems = explain_fitness(best_schedule)

print("\nProvjera rasporeda:")

if not problems:
    print("Raspored nema konflikata ni dodatnih kazni.")
else:
    for problem in problems:
        print("-", problem)
plt.figure(figsize=(10, 5))

plt.plot(
    range(1, len(fitness_history) + 1),
    fitness_history,
    marker="o"
)

plt.title("Fitness vrijednost kroz generacije")
plt.xlabel("Generacija")
plt.ylabel("Fitness")
plt.grid(True)

plt.savefig("results/fitness_plot.png")

plt.close()

print("Graf sačuvan u results/fitness_plot.png")