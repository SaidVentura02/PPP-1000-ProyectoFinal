<?php
/*
    @author jose.inestroza@unah.edu.hn, said.ventura@unah.hn
    @version 0.1.1
    @date 2026/11/26
    @since 2026/11/26
*/

$pathDataModel = __DIR__."/../../data-model/data-model.pl";
$pathPython = __DIR__."/../python/proccess-tourists-destinations-data.py";

$fix = fn($text) => str_replace("'","\"",$text);

$getTouristsDestinations = fn() => $fix(shell_exec("swipl -s \"$pathDataModel\" -g \"forall((turista(N,_,D,_,Gr), parada(Gr,_,Dest)), format('~w,~w,~w~n',[N,D,Dest]))\" -t halt | python3 \"$pathPython\" "));

return [
    "getTouristsDestinations" => $getTouristsDestinations
];
