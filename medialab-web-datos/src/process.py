<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Esperanza de vida según la OMS</title>

    <!-- Google Font -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap" rel="stylesheet">

    <style>
        body {
            font-family: 'Inter', sans-serif;
            margin: 0;
            background: #f4f6f8;
            color: #333;
            line-height: 1.6;
        }

        header {
            background: linear-gradient(135deg, #2c3e50, #4ca1af);
            color: white;
            padding: 60px 20px;
            text-align: center;
        }

        section {
            max-width: 900px;
            margin: auto;
            padding: 40px 20px;
            background: white;
            margin-top: 20px;
            border-radius: 8px;
        }

        h2 {
            border-bottom: 3px solid #4ca1af;
            padding-bottom: 5px;
        }

        a {
            color: #4ca1af;
            text-decoration: none;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }

        th, td {
            padding: 10px;
            border-bottom: 1px solid #ddd;
            text-align: center;
        }

        th {
            background: #f0f0f0;
        }

        tr:hover {
            background-color: #eef6f8;
        }

        footer {
            text-align: center;
            padding: 20px;
            font-size: 0.9em;
            color: #666;
        }

        .btn-top {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: #4ca1af;
            color: white;
            border: none;
            padding: 10px 14px;
            border-radius: 50%;
            cursor: pointer;
        }
    </style>
</head>

<body id="inicio">

<header>
    <h1>Esperanza de vida según la OMS</h1>
    <p><strong>Autora:</strong> Alexiia Viidal<br>
       <strong>Fecha:</strong> Enero 2026</p>
</header>

<section>
    <h2>¿Qué se buscó responder?</h2>
    <p>
        Este proyecto analiza datos de la Organización Mundial de la Salud (OMS)
        para identificar qué países o regiones presentan mayores valores promedio
        de esperanza de vida, a partir del indicador WHOSIS_000001.
    </p>
</section>

<section id="datos">
    <h2>Descarga de datos</h2>
    <ul>
        <li><a href="../data/raw.csv" download>Descargar raw.csv</a></li>
        <li><a href="../data/clean.csv" download>Descargar clean.csv</a></li>
        <li><a href="../data/summary.csv" download>Descargar summary.csv</a></li>
    </ul>
</section>

<section>
    <h2>Resumen de datos (Top 10)</h2>

    <table id="tabla">
        <thead>
            <tr>
                <th>País / Región</th>
                <th>Esperanza de vida promedio</th>
            </tr>
        </thead>
        <tbody></tbody>
    </table>
</section>

<section>
    <h2>Hallazgos principales</h2>
    <ul>
        <li>Las regiones con mayores ingresos presentan, en promedio, mayor esperanza de vida.</li>
        <li>Existen diferencias importantes entre regiones incluso dentro de un mismo continente.</li>
        <li>El indicador permite observar brechas persistentes en salud a nivel global.</li>
    </ul>
</section>

<footer>
    Proyecto académico – Sesión 7 – Periodismo de Datos
</footer>

<button class="btn-top" onclick="window.scrollTo({top: 0, behavior: 'smooth'});">↑</button>

<script>
fetch("../data/summary.csv")
    .then(response => response.text())
    .then(text => {
        const rows = text.trim().split("\n").slice(1);
        const tbody = document.querySelector("#tabla tbody");

        rows.forEach(row => {
            const [lugar, valor] = row.split(",");
            const tr = document.createElement("tr");
            tr.innerHTML = `<td>${lugar}</td><td>${Number(valor).toFixed(2)}</td>`;
            tbody.appendChild(tr);
        });
    });
</script>

</body>
</html>
