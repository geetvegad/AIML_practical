% Visual Prolog 5.2 syntax version of Practical 1
domains
  name, subject = symbol
predicates
  nondeterm enrolled(name, subject)
clauses
  enrolled(geet, ai).
  enrolled(geet, python).
  enrolled(aman, ai).
goal
  enrolled(Who, ai).
