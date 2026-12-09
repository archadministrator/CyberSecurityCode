

if (document.getElementById("loginForm")){
  
}


//API LOGIN
const API_URL = "http://localhost:8080"

async function login(){
  const response = fetch(`${API_URL}$/login`, "POST")

  alert(response)
}