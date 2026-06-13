import random
import copy
random.seed(44)
from models import ClassSession
from data import courses, rooms, timeslots, group_sizes


def generate_random_schedule():
    schedule = []

    for course in courses:
        room = random.choice(rooms)
        timeslot = random.choice(timeslots)

        session = ClassSession(
            course=course,
            room=room,
            timeslot=timeslot
        )

        schedule.append(session)

    return schedule


def get_time_order(timeslot_id):
    return (timeslot_id - 1) % 4


def add_soft_constraint_penalties(schedule):
    penalty = 0

    professor_day_count = {}
    group_day_times = {}

    for session in schedule:
        professor_day_key = (
            session.course.professor_id,
            session.timeslot.day
        )

        professor_day_count[professor_day_key] = (
            professor_day_count.get(professor_day_key, 0) + 1
        )

        group_day_key = (
            session.course.group,
            session.timeslot.day
        )

        if group_day_key not in group_day_times:
            group_day_times[group_day_key] = []

        group_day_times[group_day_key].append(
            get_time_order(session.timeslot.id)
        )

    for count in professor_day_count.values():
        if count > 3:
            penalty += (count - 3) * 30

    for times in group_day_times.values():
        times.sort()

        for i in range(len(times) - 1):
            gap = times[i + 1] - times[i]

            if gap > 1:
                penalty += 20

    return penalty


def calculate_fitness(schedule):
    fitness = 1000
    penalty = 0

    professor_times = set()
    group_times = set()
    room_times = set()

    for session in schedule:
        professor_key = (session.course.professor_id, session.timeslot.id)
        group_key = (session.course.group, session.timeslot.id)
        room_key = (session.room.id, session.timeslot.id)

        group_size = group_sizes[session.course.group]

        if group_size > session.room.capacity:
            penalty += 100

        if professor_key in professor_times:
            penalty += 100
        else:
            professor_times.add(professor_key)

        if group_key in group_times:
            penalty += 100
        else:
            group_times.add(group_key)

        if room_key in room_times:
            penalty += 100
        else:
            room_times.add(room_key)

    penalty += add_soft_constraint_penalties(schedule)

    return fitness - penalty


def explain_fitness(schedule):
    problems = []

    professor_times = {}
    group_times = {}
    room_times = {}

    professor_day_count = {}
    group_day_times = {}

    for session in schedule:
        professor_key = (session.course.professor_id, session.timeslot.id)
        group_key = (session.course.group, session.timeslot.id)
        room_key = (session.room.id, session.timeslot.id)

        group_size = group_sizes[session.course.group]

        if group_size > session.room.capacity:
            problems.append(
                f"Kapacitet: {session.course.group} ima {group_size} studenata, "
                f"a sala {session.room.name} ima {session.room.capacity} mjesta."
            )

        if professor_key in professor_times:
            problems.append(
                f"Profesor konflikt: profesor ID {session.course.professor_id} "
                f"ima dva časa u terminu {session.timeslot.day} {session.timeslot.time}."
            )
        else:
            professor_times[professor_key] = session

        if group_key in group_times:
            problems.append(
                f"Grupa konflikt: {session.course.group} ima dva časa u terminu "
                f"{session.timeslot.day} {session.timeslot.time}."
            )
        else:
            group_times[group_key] = session

        if room_key in room_times:
            problems.append(
                f"Sala konflikt: {session.room.name} je zauzeta više puta u terminu "
                f"{session.timeslot.day} {session.timeslot.time}."
            )
        else:
            room_times[room_key] = session

        professor_day_key = (
            session.course.professor_id,
            session.timeslot.day
        )

        professor_day_count[professor_day_key] = (
            professor_day_count.get(professor_day_key, 0) + 1
        )

        group_day_key = (
            session.course.group,
            session.timeslot.day
        )

        if group_day_key not in group_day_times:
            group_day_times[group_day_key] = []

        group_day_times[group_day_key].append(
            get_time_order(session.timeslot.id)
        )

    for (professor_id, day), count in professor_day_count.items():
        if count > 3:
            problems.append(
                f"Soft ograničenje: profesor ID {professor_id} ima {count} "
                f"predavanja na dan {day}, što je više od 3."
            )

    for (group, day), times in group_day_times.items():
        times.sort()

        for i in range(len(times) - 1):
            gap = times[i + 1] - times[i]

            if gap > 1:
                problems.append(
                    f"Soft ograničenje: {group} ima pauzu dužu od 2h "
                    f"na dan {day}."
                )

    return problems


def generate_population(population_size):
    population = []

    for _ in range(population_size):
        schedule = generate_random_schedule()
        population.append(schedule)

    return population


def selection(population):
    population.sort(
        key=lambda schedule: calculate_fitness(schedule),
        reverse=True
    )

    survivors = population[:len(population) // 2]

    return survivors


def crossover(parent1, parent2):
    split_point = len(parent1) // 2

    child = (
        copy.deepcopy(parent1[:split_point])
        + copy.deepcopy(parent2[split_point:])
    )

    return child


def mutation(schedule, mutation_rate=0.1):
    mutated_schedule = copy.deepcopy(schedule)

    for i in range(len(mutated_schedule)):
        if random.random() < mutation_rate:
            session = mutated_schedule[i]

            if random.choice([True, False]):
                session.timeslot = random.choice(timeslots)
            else:
                session.room = random.choice(rooms)

    return mutated_schedule


def evolve(
    population_size=50,
    generations=100,
    mutation_rate=0.1
):
    population = generate_population(population_size)
    fitness_history = []

    for generation in range(generations):
        population = selection(population)

        best_fitness = calculate_fitness(population[0])
        fitness_history.append(best_fitness)

        new_population = population.copy()

        while len(new_population) < population_size:
            parent1 = random.choice(population)
            parent2 = random.choice(population)

            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)

            new_population.append(child)

        population = new_population

    population.sort(
        key=lambda schedule: calculate_fitness(schedule),
        reverse=True
    )

    best_schedule = population[0]

    return best_schedule, fitness_history