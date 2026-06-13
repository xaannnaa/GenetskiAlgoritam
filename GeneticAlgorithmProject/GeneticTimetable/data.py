from models import Professor, Course, Room, TimeSlot


professors = [
    Professor(1, "Marko Simeunović"),
    Professor(2, "Luka Laković"),
    Professor(3, "Stevan Čakić"),
    Professor(4, "Marija Orlandić"),
    Professor(5, "Milica Vukotić"),
    Professor(6, "Ivan Jovović"),
    Professor(7, "Dejan Babić"),
    Professor(8, "Nela Milošević"),
    Professor(9, "Tomo Popović"),
    Professor(10, "Maja Drakić-Grgur"),
    Professor(11, "Ivana Katnić"),
]


courses = [
    Course(1, "Mikroekonomija I", 1, "Grupa 1"),
    Course(2, "Ekonomija i razvoj", 1, "Grupa 1"),
    Course(3, "Primijenjena matematika", 2, "Grupa 1"),
    Course(4, "Uvod u programiranje", 3, "Grupa 1"),
    Course(5, "Makroekonomija I", 1, "Grupa 1"),
    Course(6, "Kvantitativni metodi odlučivanja", 2, "Grupa 2"),
    Course(7, "Preduzetništvo i inovacije", 5, "Grupa 2"),
    Course(8, "Poslovni informacioni sistemi i tehnologije", 6, "Grupa 2"),
    Course(9, "Strani jezik", 5, "Grupa 2"),
    Course(10, "Praktična psihofilozofija", 10, "Grupa 2"),
    Course(11, "Informacione tehnologije", 6, "Grupa 3"),
    Course(12, "Finansijska tržišta", 1, "Grupa 3"),
    Course(13, "Baze podataka", 4, "Grupa 3"),
    Course(14, "JAVA", 3, "Grupa 3"),
    Course(15, "Matematika", 2, "Grupa 3"),
    Course(16, "Institucije Evropske unije", 11, "Grupa 4"),
    Course(17, "Geografski informacioni sistemi", 6, "Grupa 4"),
    Course(18, "Međunarodni marketing", 5, "Grupa 4"),
    Course(19, "Upravljanje projektima", 7, "Grupa 4"),
    Course(20, "Analiza i dizajn informacionih sistema", 4, "Grupa 4"),
    Course(21, "Statistika i ekonometrija", 8, "Grupa 5"),
    Course(22, "Programiranje i algoritmi", 3, "Grupa 5"),
    Course(23, "Geopolitika i biznis", 11, "Grupa 5"),
    Course(24, "Upravljanje informacionim tehnologijama", 7, "Grupa 5"),
    Course(25, "Web dizajn", 3, "Grupa 5"),
    Course(26, "Savremene tehnologije", 6, "Grupa 5"),
    Course(27, "Javne finansije i razvoj", 1, "Grupa 6"),
    Course(28, "Računovodstvo I", 5, "Grupa 6"),
    Course(29, "Ekonomske ideje: istorija i razvoj", 11, "Grupa 6"),
    Course(30, "Preduzetnički menadžment", 5, "Grupa 6"),
    Course(31, "Strukture podataka i algoritmi", 3, "Grupa 6"),
    Course(32, "Informacioni sistemi za podršku odlučivanju", 7, "Grupa 6"),
    Course(33, "Kompjuterske mreže", 4, "Grupa 3"),
    Course(34, "Projekat za korisnika", 9, "Grupa 4"),
]

rooms = [
    Room(1, "AS", 150),
    Room(2, "A1", 200),
    Room(3, "A2", 200),
    Room(4, "PS", 70),
]
group_sizes = {
    "Grupa 1": 120,
    "Grupa 2": 100,
    "Grupa 3": 90,
    "Grupa 4": 60,
    "Grupa 5": 50,
    "Grupa 6": 50,
}

timeslots = [
    TimeSlot(1, "Ponedjeljak", "08:00-09:30"),
    TimeSlot(2, "Ponedjeljak", "09:45-11:15"),
    TimeSlot(3, "Ponedjeljak", "11:45-13:15"),
    TimeSlot(4, "Ponedjeljak", "13:30-15:00"),

    TimeSlot(5, "Utorak", "08:00-09:30"),
    TimeSlot(6, "Utorak", "09:45-11:15"),
    TimeSlot(7, "Utorak", "11:45-13:15"),
    TimeSlot(8, "Utorak", "13:30-15:00"),

    TimeSlot(9, "Srijeda", "08:00-09:30"),
    TimeSlot(10, "Srijeda", "09:45-11:15"),
    TimeSlot(11, "Srijeda", "11:45-13:15"),
    TimeSlot(12, "Srijeda", "13:30-15:00"),

    TimeSlot(13, "Četvrtak", "08:00-09:30"),
    TimeSlot(14, "Četvrtak", "09:45-11:15"),
    TimeSlot(15, "Četvrtak", "11:45-13:15"),
    TimeSlot(16, "Četvrtak", "13:30-15:00"),

    TimeSlot(17, "Petak", "08:00-09:30"),
    TimeSlot(18, "Petak", "09:45-11:15"),
    TimeSlot(19, "Petak", "11:45-13:15"),
    TimeSlot(20, "Petak", "13:30-15:00"),
]