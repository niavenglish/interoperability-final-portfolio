
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Vehicle Safety Systems</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }

        h1 {
            color: #333;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            background-color: white;
        }

        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: left;
        }

        th {
            background-color: #333;
            color: white;
        }

        tr:nth-child(even) {
            background-color: #f2f2f2;
        }

        #status {
            margin: 15px 0;
        }

        .error {
            color: red;
        }
    </style>
</head>
<body>

    <h1>Active Safety System Vehicle Data</h1>

    <p>
        Data retrieved from the NHTSA public API.
    </p>

    <p id="status">Loading vehicle data...</p>

    <table id="vehicleTable" hidden>
        <thead>
            <tr>
                <th>ID</th>
                <th>Variable Name</th>
                <th>Group Name</th>
                <th>Data Type</th>
            </tr>
        </thead>
        <tbody id="vehicleData"></tbody>
    </table>

    <script>
        const apiURL =
            "https://vpic.nhtsa.dot.gov/api/vehicles/GetVehicleVariableList?format=json";

        async function fetchVehicleData() {
            const status = document.getElementById("status");
            const table = document.getElementById("vehicleTable");
            const tbody = document.getElementById("vehicleData");

            status.textContent = "Loading vehicle data...";
            status.className = "";
            table.hidden = true;
            tbody.replaceChildren();

            try {
                const response = await fetch(apiURL);

                if (!response.ok) {
                    throw new Error("Failed to retrieve vehicle data.");
                }

                const data = await response.json();

                if (!Array.isArray(data.Results)) {
                    throw new Error("Unexpected API response format.");
                }

                // Filter for Active Safety System only
                const filteredData = data.Results.filter(
                    item => item.GroupName === "Active Safety System"
                );

                filteredData.forEach(item => {
                    const row = document.createElement("tr");

                    const values = [
                        item.ID,
                        item.Name,
                        item.GroupName,
                        item.DataType
                    ];

                    values.forEach(value => {
                        const cell = document.createElement("td");
                        cell.textContent = value ?? "";
                        row.appendChild(cell);
                    });

                    tbody.appendChild(row);
                });

                status.textContent =
                    filteredData.length + " matching records found.";

                table.hidden = filteredData.length === 0;

            } catch (error) {
                status.textContent = "Error: " + error.message;
                status.className = "error";
            }
        }

        fetchVehicleData();
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
