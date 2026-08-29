const http = require("http");
const fs = require("fs");
const querystring = require("querystring");
const path = require("path");

const server = http.createServer((req, res) => {

    // GET request - display the HTML form
    if (req.method === "GET" && req.url === "/") {

        const filePath = path.join(__dirname, "index.html");

        fs.readFile(filePath, "utf8", (err, data) => {

            if (err) {
                res.writeHead(500, { "Content-Type": "text/plain" });
                res.end("Error loading form");
                return;
            }

            res.writeHead(200, { "Content-Type": "text/html" });
            res.end(data);
        });

    }

    // POST request - receive form data
    else if (req.method === "POST" && req.url === "/register") {

        let body = "";

        // Receive the form data
        req.on("data", chunk => {
            body += chunk.toString();
        });

        // When all data is received
        req.on("end", () => {

            // Convert form data into an object
            const formData = querystring.parse(body);

            // Create registration text
            const registration =
                `Full Name: ${formData.fullName}\n` +
                `Email: ${formData.email}\n` +
                `Workshop Name: ${formData.workshopName}\n` +
                `Number of Participants: ${formData.participants}\n` +
                `-----------------------------\n`;

            // Append registration to the file
            const filePath = path.join(
                __dirname,
                "workshop_registrations.txt"
            );

            fs.appendFile(filePath, registration, (err) => {

                if (err) {
                    res.writeHead(500, { "Content-Type": "text/plain" });
                    res.end("Error saving registration");
                    return;
                }

                res.writeHead(200, { "Content-Type": "text/plain" });
                res.end("Workshop Registration Successful!");
            });
        });

    }

    // If URL doesn't match
    else {
        res.writeHead(404, { "Content-Type": "text/plain" });
        res.end("Page Not Found");
    }

});

// Start the server
server.listen(3000, () => {
    console.log("Server running at http://localhost:3000");
});