const http = require("http");
const fs = require("fs");

const server = http.createServer((req, res) => {

    if (req.url === "/") {

        res.setHeader("Content-Type", "text/html");

        res.end(`
            <h1>Enter Your Name</h1>

            <form action="/process" method="GET">

                <label>Enter Name:</label>
                <input type="text" name="name" required>

                <br><br>

                <button type="submit">Submit</button>

            </form>
        `);
    }

    else if (req.url.startsWith("/process")) {

        const url = new URL(req.url, "http://localhost:3000");

        const name = url.searchParams.get("name");

        fs.appendFile("names.txt", name + "\n", (err) => {

            if (err) {
                res.statusCode = 500;
                res.end("Error saving name");
                return;
            }

            res.setHeader("Content-Type", "text/html");

            res.end(`
                <h1 id="result">Hello ${name}</h1>
            `);
        });
    }

    // Invalid URL
    else {

        res.statusCode = 404;
        res.end("Page Not Found");
    }
});

server.listen(3000, "localhost", () => {
    console.log("Server running at http://localhost:3000");
});