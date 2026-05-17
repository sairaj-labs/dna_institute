async function register() {
  try {
    const response = await fetch(
      "https://zv6m13n2-8000.inc1.devtunnels.ms/auth/register",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          first_name: "Sairaj",
          last_name: "Dusane",
          email: "sairaj@test2.com",
          password: "12345678",
          degree: "BTech",
          title: "Student",
          passing_year: 2025
        })
      }
    );

    console.log("STATUS:", response.status);

    const data = await response.json();

    console.log("JSON RESPONSE:", data);

  } catch (error) {
    console.log("ERROR:", error);
  }
}

register();