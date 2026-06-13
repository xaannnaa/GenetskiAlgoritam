from dataclasses import dataclass


@dataclass
class Professor:
    id: int
    name: str


@dataclass
class Course:
    id: int
    name: str
    professor_id: int
    group: str
    duration: int = 1


@dataclass
class Room:
    id: int
    name: str
    capacity: int


@dataclass
class TimeSlot:
    id: int
    day: str
    time: str


@dataclass
class ClassSession:
    course: Course
    room: Room
    timeslot: TimeSlot