% class(Subject, Faculty, Day, Time, Room)
class(ai, dr_sharma, monday, '09:00', r101).
class(python, prof_verma, monday, '10:00', lab2).
class(dbms, dr_khan, tuesday, '09:00', r102).
class(maths, prof_rao, wednesday, '11:00', r101).

teaches(F, S) :- class(S, F, _, _, _).
run :- teaches(dr_sharma, S), format("Dr Sharma teaches: ~w~n", [S]),
       class(python, F, _, _, R), format("Python: faculty ~w, room ~w~n", [F, R]),
       findall(Sub, class(Sub, _, _, _, r101), L), format("Subjects in r101: ~w~n", [L]),
       forall(class(Sb, Fc, monday, T, Rm), format("Monday ~w ~w ~w ~w~n", [T, Sb, Fc, Rm])).
