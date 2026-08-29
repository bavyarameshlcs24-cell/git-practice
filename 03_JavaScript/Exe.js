const http = require("http");
const fs = require("fs");
const path = require("path");

const server = http.createServer((req, res) => {
  console.log("Request received");
  console.log(req.method, req.url);

  res.setHeader("Content-Type", "text/html");

  if (req.url === "/") {
    fs.readFile(path.join(__dirname, "index1.html"), "utf8", (err, data) => {
      if (err) {
        console.error("Error loading index1.html", err);
        res.statusCode = 500;
        res.end("Error loading index1.html");
      } else {
        res.write(data);
        res.end();
      }a
    });

  } else if (req.url === "/about") {
    fs.readFile(path.join(__dirname, "about.html"), "utf8", (err, data) => {
      if (err) {
        console.error("Error loading about.html", err);
        res.statusCode = 500;
        res.end("Error loading about.html");
      } else {
        res.write(data);
        res.end();
      }
    });

  } else if (req.url === "/contact") {
    fs.readFile(path.join(__dirname, "contact.html"), "utf8", (err, data) => {
      if (err) {
        console.error("Error loading contact.html", err);
        res.statusCode = 500;
        res.end("Error loading contact.html");
      } else {
        res.write(data);
        res.end();
      }
    });

  } else {
    res.statusCode = 404;
    res.end("Page not found");
  }
});

server.listen(3000, "localhost", () => {
  console.log("Server is running on http://localhost:3000");
});