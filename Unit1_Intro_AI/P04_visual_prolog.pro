% Visual Prolog 5.2 syntax version of Practical 4
domains
  subject, faculty, room = symbol
predicates
  nondeterm class(subject, faculty, room)
clauses
  class(ai, dr_sharma, r101).
  class(python, prof_verma, lab2).
  class(dbms, dr_khan, r102).
goal
  class(Subject, Faculty, Room).
