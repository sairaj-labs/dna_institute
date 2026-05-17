async function login() {
  try {
    const formData = new URLSearchParams();

    formData.append("username", "sairaj@test.com");
    formData.append("password", "12345678");

    const response = await fetch(
      "https://zv6m13n2-8000.inc1.devtunnels.ms/auth/login",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded"
        },
        body: formData
      }
    );

    const data = await response.json();

    console.log("LOGIN RESPONSE:", data);


    console.log("TOKEN SAVED");

  } catch (error) {
    console.log(error);
  }
}

login();