function login(username, password, callback)
{
    console.log("Checking login details...");

    setTimeout(() => {

        if(username === "admin" && password === "1234")
        {
            callback(null, "Login Successful");
        }
        else
        {
            callback("Invalid Username or Password", null);
        }

    }, 2000);
}

function displayLoginResult(error, message)
{
    if(error)
    {
        console.log("Error:", error);
    }
    else
    {
        console.log(message);
    }
}

console.log("Login process started");

login("admin", "1234", displayLoginResult);

console.log("Waiting for login response...");
