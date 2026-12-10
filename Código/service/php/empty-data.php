<?php
/*
    @author jose.inestroza@unah.edu.hn, said.ventura@unah.hn
    @version 0.1.0
    @date 2026/11/28
    @since 2026/11/28
*/

$pathDataModel = __DIR__."/../../data-model/data-model.pl";
$pathServerLog = "/var/log/apache2/";
$pathDataServerLog = "/var/log/apache2/data-model.pl";


$emptyData = fn() => shell_exec("sudo cp \"$pathDataModel\" \"$pathDataServerLog\"; sudo rm \"$pathDataModel\"; sudo mv \"$pathDataServerLog\" \"$pathServerLog\"\"CDM_$(date +%Y%m%d%H%M%S).pl\"");



return [
    "emptyData" => $emptyData
];