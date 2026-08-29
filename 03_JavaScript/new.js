const http = require("http");
const fs = require("fs");
 
const server = http.createServer((req, res) => {
 
    if (req.url === "/") {
        fs.readFile("new.html", "utf8", (err, data) => {
            res.setHeader("Content-Type", "text/html");
            res.end(data);
        });
 
    } else if (req.url.startsWith("/process")) {
 
        const url = new URL(req.url, "http://localhost:3000");
        const username = url.searchParams.get("username");
 
        res.setHeader("Content-Type", "text/html");
        res.end("Username is: " + username);
 
    } else {
        res.statusCode = 404;
        res.end("Page not found");
    }
});
 
server.listen(3000, () => {
    console.log("Server running at http://localhost:3000");
});