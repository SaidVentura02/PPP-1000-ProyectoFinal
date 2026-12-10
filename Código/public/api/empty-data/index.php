<?php
/*
    @author jose.inestroza@unah.edu.hn, said.ventura@unah.hn
    @version 0.1.0
    @date 2026/11/28
    @since 2026/11/28
*/

    [
        "emptyData" => $emptyData
    ] = include __DIR__."/../../../service/php/empty-data.php";

    header("Content-Type:application/json");

    $response = [
        'status' => 'success',
        'message' => 'Enviando respuesta desde el servidor',
        'data' => $emptyData()
    ];

    echo json_encode($response);
?>